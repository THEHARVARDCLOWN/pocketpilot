package in.pocketpilot.app;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.provider.Settings;
import android.webkit.JavascriptInterface;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import org.json.JSONObject;
import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.util.Locale;

public class MainActivity extends Activity {
    private static final String HOST = "appassets.androidplatform.net";
    private WebView web;

    @Override public void onCreate(Bundle saved) {
        super.onCreate(saved);
        web = new WebView(this);
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setDomStorageEnabled(true);
        web.getSettings().setAllowFileAccess(false);
        web.getSettings().setAllowContentAccess(false);
        web.addJavascriptInterface(new Bridge(), "PocketPilotAndroid");
        web.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return !isLocal(request.getUrl());
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri uri = request.getUrl();
                if (!isLocal(uri)) return missing();
                String path = uri.getPath();
                if (path == null || !path.startsWith("/assets/") || path.contains("..")) return missing();
                String asset = "www/" + path.substring("/assets/".length());
                try {
                    InputStream stream = getAssets().open(asset);
                    return new WebResourceResponse(mime(asset), "UTF-8", stream);
                } catch (Exception ignored) { return missing(); }
            }
        });
        setContentView(web);
        web.loadUrl("https://" + HOST + "/assets/index.html");
    }

    private static boolean isLocal(Uri uri) {
        return "https".equals(uri.getScheme()) && HOST.equals(uri.getHost());
    }
    private static String mime(String name) {
        String n = name.toLowerCase(Locale.ROOT);
        if (n.endsWith(".html")) return "text/html";
        if (n.endsWith(".css")) return "text/css";
        if (n.endsWith(".js")) return "application/javascript";
        if (n.endsWith(".svg")) return "image/svg+xml";
        if (n.endsWith(".png")) return "image/png";
        if (n.endsWith(".jpg")) return "image/jpeg";
        return "application/octet-stream";
    }
    private static WebResourceResponse missing() {
        return new WebResourceResponse("text/plain", "UTF-8", 404, "Not found",
            java.util.Collections.emptyMap(), new ByteArrayInputStream(new byte[0]));
    }
    private boolean notificationAccess() {
        String enabled = Settings.Secure.getString(getContentResolver(), "enabled_notification_listeners");
        if (enabled == null) return false;
        ComponentName component = new ComponentName(this, PaymentListener.class);
        for (String item : enabled.split(":")) {
            ComponentName parsed = ComponentName.unflattenFromString(item);
            if (component.equals(parsed)) return true;
        }
        return false;
    }
    public class Bridge {
        @JavascriptInterface public boolean hasNotificationAccess() { return notificationAccess(); }
        @JavascriptInterface public boolean captureEnabled() { return PaymentStore.enabled(MainActivity.this); }
        @JavascriptInterface public void setCaptureEnabled(boolean enabled) {
            PaymentStore.setEnabled(MainActivity.this, enabled);
        }
        @JavascriptInterface public void openNotificationSettings() {
            runOnUiThread(() -> {
                try { startActivity(new Intent(Settings.ACTION_NOTIFICATION_LISTENER_SETTINGS)); }
                catch (Exception ignored) { }
            });
        }
        @JavascriptInterface public String pendingPayments() { return PaymentStore.list(MainActivity.this); }
        @JavascriptInterface public void acknowledgePayments(String ids) { PaymentStore.ack(MainActivity.this, ids); }
        @JavascriptInterface public void requestAI(String id, String path, String body) {
            new Thread(() -> {
                JSONObject result = AiRequests.run(path, body);
                runOnUiThread(() -> {
                    if (web != null) web.evaluateJavascript(
                        "window.pocketPilotAIResult && window.pocketPilotAIResult(" +
                        JSONObject.quote(id) + "," + JSONObject.quote(result.toString()) + ")", null);
                });
            }).start();
        }
    }
    @Override protected void onResume() {
        super.onResume();
        if (web != null) web.evaluateJavascript("window.pocketPilotResume && window.pocketPilotResume()", null);
    }
    @Override public void onBackPressed() {
        if (web == null) { super.onBackPressed(); return; }
        web.evaluateJavascript("window.pocketPilotBack ? window.pocketPilotBack() : false", result -> {
            if (!"true".equals(result)) finish();
        });
    }
    @Override protected void onDestroy() {
        if (web != null) { web.destroy(); web = null; }
        super.onDestroy();
    }
}
