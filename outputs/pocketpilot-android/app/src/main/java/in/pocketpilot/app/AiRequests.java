package in.pocketpilot.app;

import org.json.JSONArray;
import org.json.JSONObject;
import java.io.ByteArrayOutputStream;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;

final class AiRequests {
    private static JSONObject error(String message) {
        JSONObject result = new JSONObject();
        try { result.put("error", message); } catch (Exception ignored) { }
        return result;
    }
    static JSONObject run(String path, String body) {
        boolean weekly = "/api/weekly-coach".equals(path);
        if (!weekly && !"/api/recap".equals(path)) return error("Unknown request.");
        HttpURLConnection connection = null;
        try {
            JSONObject input = new JSONObject(body);
            String key = input.getString("key").trim(), model = input.getString("model").trim();
            String provider = input.optString("provider", "openai");
            boolean groq = "groq".equals(provider);
            if (!groq && !"openai".equals(provider)) return error("Unknown AI provider.");
            String providerName = groq ? "Groq" : "OpenAI";
            if (key.isEmpty() || key.length() > 500 || model.isEmpty() || model.length() > 80)
                return error("Check your API settings.");
            input.remove("key"); input.remove("model"); input.remove("provider");
            JSONObject payload = new JSONObject();
            payload.put("model", model);
            String instructions = weekly
                ? "Coach a student using only the supplied INR aggregates. Identify one observed habit, compare the same elapsed days of the previous week when records exist, and suggest one practical action. Treat missing records as unknown. Mention limitations. Do not invent transactions or recommend investments. Return the requested JSON fields."
                : "Write a concise, supportive monthly spending recap for a student. Use only the supplied INR figures. Describe the largest category and any clear pattern, then suggest one practical action. Do not invent transactions or give investment advice. Use plain text.";
            if (groq) {
                payload.put("messages", new JSONArray()
                    .put(new JSONObject().put("role", "system").put("content", instructions))
                    .put(new JSONObject().put("role", "user").put("content", input.toString())));
                // Reasoning tokens count towards this limit.
                payload.put("max_completion_tokens", 1500);
                if (model.startsWith("openai/gpt-oss"))
                    payload.put("reasoning_effort", "low").put("include_reasoning", false);
            } else {
                payload.put("instructions", instructions);
                payload.put("input", input.toString());
                payload.put("store", false);
                payload.put("max_output_tokens", 350);
            }
            if (weekly) {
                JSONObject properties = new JSONObject();
                JSONArray required = new JSONArray();
                for (String field : new String[]{"observation", "comparison", "action", "limitation"}) {
                    properties.put(field, new JSONObject().put("type", "string")); required.put(field);
                }
                JSONObject schema = new JSONObject().put("type", "object").put("properties", properties)
                    .put("required", required).put("additionalProperties", false);
                JSONObject format = new JSONObject().put("name", "weekly_coach")
                    .put("strict", true).put("schema", schema);
                if (groq) payload.put("response_format",
                    new JSONObject().put("type", "json_schema").put("json_schema", format));
                else payload.put("text", new JSONObject().put("format", format.put("type", "json_schema")));
            }
            connection = (HttpURLConnection) new URL(groq
                ? "https://api.groq.com/openai/v1/chat/completions" : "https://api.openai.com/v1/responses").openConnection();
            connection.setRequestMethod("POST");
            connection.setConnectTimeout(20000); connection.setReadTimeout(60000);
            connection.setDoOutput(true);
            connection.setRequestProperty("Content-Type", "application/json");
            connection.setRequestProperty("Authorization", "Bearer " + key);
            try (OutputStream out = connection.getOutputStream()) {
                out.write(payload.toString().getBytes(StandardCharsets.UTF_8));
            }
            int status = connection.getResponseCode();
            if (status < 200 || status >= 300) {
                if (status == 401) return error(providerName + " rejected the API key. Check Settings.");
                if (status == 429) return error(providerName + " usage or rate limit reached. Try again later.");
                return error(providerName + " could not complete the request. Check the model and account.");
            }
            ByteArrayOutputStream bytes = new ByteArrayOutputStream();
            try (InputStream in = connection.getInputStream()) {
                byte[] buffer = new byte[4096]; int count;
                while ((count = in.read(buffer)) != -1) bytes.write(buffer, 0, count);
            }
            JSONObject response = new JSONObject(bytes.toString("UTF-8"));
            JSONArray output = response.optJSONArray("output");
            StringBuilder text = new StringBuilder();
            if (output != null) for (int i = 0; i < output.length(); i++) {
                JSONObject item = output.optJSONObject(i);
                JSONArray content = item == null ? null : item.optJSONArray("content");
                if (content == null) continue;
                for (int j = 0; j < content.length(); j++) {
                    JSONObject part = content.optJSONObject(j);
                    if (part != null && "output_text".equals(part.optString("type")))
                        text.append(part.optString("text"));
                }
            }
            JSONArray choices = response.optJSONArray("choices");
            JSONObject choice = choices == null ? null : choices.optJSONObject(0);
            JSONObject message = choice == null ? null : choice.optJSONObject("message");
            if (message != null && !message.isNull("content")) text.append(message.optString("content"));
            if (text.length() == 0) return error("The model returned no text. Try again.");
            return weekly ? new JSONObject().put("coach", new JSONObject(text.toString()))
                          : new JSONObject().put("text", text.toString());
        } catch (Exception ignored) {
            return error("Could not complete the AI request. Check your connection and try again.");
        } finally { if (connection != null) connection.disconnect(); }
    }
}
