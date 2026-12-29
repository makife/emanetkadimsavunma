package com.ergan.emanetkadimsavunma;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.ValueCallback;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.util.HashMap;
import java.util.Map;

/** Oyunu APK içindeki dosyalardan açar. İnternet izni yoktur, tüm istekler assets klasöründen karşılanır. */
public class MainActivity extends Activity {
    private static final String HOST = "usturlap.local";
    private WebView web;

    @SuppressLint("SetJavaScriptEnabled")
    @Override protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON | WindowManager.LayoutParams.FLAG_HARDWARE_ACCELERATED);
        if (Build.VERSION.SDK_INT >= 28) try { // çentik alanını da kullan
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.getClass().getField("layoutInDisplayCutoutMode").setInt(p, 1);
            getWindow().setAttributes(p);
        } catch (Exception ignored) { }
        web = new WebView(this);
        web.setBackgroundColor(0xff16110d);
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(false);
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        web.setWebViewClient(new Client());
        setContentView(web);
        web.loadUrl("https://" + HOST + "/index.html");
        geriDinle();
        immersive();
    }

    private void immersive() {
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN
            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) immersive(); }
    @Override protected void onPause() { web.evaluateJavascript("window.gamePause&&gamePause(true)", null); web.onPause(); super.onPause(); }
    @Override protected void onResume() { super.onResume(); web.onResume(); web.evaluateJavascript("window.gamePause&&gamePause(false)", null); immersive(); }
    @Override protected void onDestroy() { web.destroy(); super.onDestroy(); }

    /** Android 16'yı hedefleyen uygulamada onBackPressed çağrılmaz, geri hareketi buradan dinlenir. Derleme eski SDK ile yapıldığı için yansıma kullanılır. */
    private void geriDinle() {
        if (Build.VERSION.SDK_INT < 33) return;
        try {
            Class<?> cb = Class.forName("android.window.OnBackInvokedCallback"), ds = Class.forName("android.window.OnBackInvokedDispatcher");
            Object d = Activity.class.getMethod("getOnBackInvokedDispatcher").invoke(this);
            Object c = java.lang.reflect.Proxy.newProxyInstance(cb.getClassLoader(), new Class<?>[]{cb}, new java.lang.reflect.InvocationHandler() {
                @Override public Object invoke(Object p, java.lang.reflect.Method m, Object[] a) {
                    if (m.getName().equals("onBackInvoked")) onBackPressed();
                    else if (m.getName().equals("hashCode")) return System.identityHashCode(p);
                    else if (m.getName().equals("equals")) return p == a[0];
                    else if (m.getName().equals("toString")) return "geri";
                    return null;
                }
            });
            ds.getMethod("registerOnBackInvokedCallback", int.class, cb).invoke(d, 0, c);
        } catch (Exception ignored) { }
    }

    /** Geri tuşu: oyundaysa ana ekrana döner, ana ekrandaysa çıkar. */
    @Override public void onBackPressed() {
        web.evaluateJavascript("window.gameBack?gameBack():false", new ValueCallback<String>() {
            @Override public void onReceiveValue(String v) { if (!"true".equals(v)) finish(); }
        });
    }

    private static String mime(String p) {
        if (p.endsWith(".html")) return "text/html";
        if (p.endsWith(".js")) return "text/javascript";
        if (p.endsWith(".css")) return "text/css";
        if (p.endsWith(".json")) return "application/json";
        if (p.endsWith(".jpg")) return "image/jpeg";
        if (p.endsWith(".webp")) return "image/webp";
        if (p.endsWith(".woff2")) return "font/woff2";
        return "application/octet-stream";
    }

    private class Client extends WebViewClient {
        @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
            Uri u = r.getUrl();
            Map<String, String> h = new HashMap<String, String>();
            h.put("Cache-Control", "no-store");
            if (HOST.equals(u.getHost()) && u.getPath() != null) try {
                String p = u.getPath().substring(1);
                String m = mime(p);
                return new WebResourceResponse(m, m.startsWith("text/") || m.endsWith("json") ? "utf-8" : null, 200, "OK", h, getAssets().open("www/" + p));
            } catch (IOException ignored) { }
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", h, new ByteArrayInputStream(new byte[0]));
        }
        /* API 24+ */ public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !HOST.equals(r.getUrl().getHost()); }
    }
}
