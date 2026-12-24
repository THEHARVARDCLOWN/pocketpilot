package in.pocketpilot.app;

import android.content.Context;
import android.content.SharedPreferences;
import org.json.JSONArray;
import org.json.JSONObject;
import java.text.SimpleDateFormat;
import java.util.Date;
import java.util.Locale;

final class PaymentStore {
    private static SharedPreferences prefs(Context c) {
        return c.getSharedPreferences("payment_inbox", Context.MODE_PRIVATE);
    }
    static boolean enabled(Context c) { return prefs(c).getBoolean("enabled", false); }
    static void setEnabled(Context c, boolean value) { prefs(c).edit().putBoolean("enabled", value).apply(); }
    private static JSONArray read(Context c) {
        try { return new JSONArray(prefs(c).getString("pending", "[]")); }
        catch (Exception ignored) { return new JSONArray(); }
    }
    static synchronized String list(Context c) { return read(c).toString(); }
    static synchronized void add(Context c, String id, String key, String merchant, long paise, long time, long when) {
        try {
            JSONArray items = read(c);
            String seen = prefs(c).getString("seen", "");
            if (("|" + seen + "|").contains("|" + id + "|")) return;
            PaymentHistory recent = PaymentHistory.load(prefs(c).getString("recent", ""));
            if (!recent.record(key, paise, merchant, time, when)) {
                prefs(c).edit().putString("recent", recent.save()).apply();
                return;
            }
            JSONObject item = new JSONObject();
            item.put("id", id); item.put("merchant", merchant); item.put("amount", paise);
            item.put("date", new SimpleDateFormat("yyyy-MM-dd", Locale.US).format(new Date(time)));
            items.put(item);
            // Bound retained fingerprints and pending records.
            while (items.length() > 200) items.remove(0);
            String[] history = (seen + "|" + id).split("\\|");
            StringBuilder bounded = new StringBuilder();
            for (int i = Math.max(0, history.length - 500); i < history.length; i++) {
                if (!history[i].isEmpty()) { if (bounded.length() > 0) bounded.append('|'); bounded.append(history[i]); }
            }
            prefs(c).edit().putString("pending", items.toString()).putString("seen", bounded.toString())
                .putString("recent", recent.save()).apply();
        } catch (Exception ignored) { }
    }
    static synchronized void ack(Context c, String ids) {
        try {
            JSONArray remove = new JSONArray(ids), old = read(c), kept = new JSONArray();
            java.util.HashSet<String> set = new java.util.HashSet<>();
            for (int i = 0; i < remove.length(); i++) set.add(remove.getString(i));
            for (int i = 0; i < old.length(); i++) {
                JSONObject item = old.getJSONObject(i);
                if (!set.contains(item.optString("id"))) kept.put(item);
            }
            prefs(c).edit().putString("pending", kept.toString()).apply();
        } catch (Exception ignored) { }
    }
}
