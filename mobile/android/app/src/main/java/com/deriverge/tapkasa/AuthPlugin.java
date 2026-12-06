package com.deriverge.tapkasa;

import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Handler;
import android.os.Looper;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/**
 * Tapkasa: přihlášení k účtu deriverge v prohlížeči (Google, Apple mimo iOS).
 *
 *   Capacitor.Plugins.TapkasaAuth.browser({ url }) → { url }
 *
 * Otevře adresu přihlášení v systémovém prohlížeči (Custom Tabs knihovna
 * v projektu není, stačí běžný VIEW intent). Server po přihlášení přesměruje
 * na com.deriverge.tapkasa://auth?signin_code=… (nebo signin_error=…);
 * filtr v AndroidManifest.xml vrátí adresu do běžící aktivity
 * (launchMode singleTask → onNewIntent) a ta jde zpátky stránce.
 * Kdo se vrátí do aplikace bez přihlášení (zavře prohlížeč), dostane
 * chybu „cancelled“. Kód z adresy vymění stránka (mobile/bridge.js,
 * tapkasa/index.html cloudBrowser), tady se nic neukládá.
 */
@CapacitorPlugin(name = "TapkasaAuth")
public class AuthPlugin extends Plugin {

    private static final String SCHEME = "com.deriverge.tapkasa";
    private static final String HOST = "auth";

    private PluginCall pending;
    /** Prohlížeč se opravdu otevřel (aktivita šla na pozadí). */
    private boolean away = false;
    private final Handler main = new Handler(Looper.getMainLooper());

    @PluginMethod
    public void browser(PluginCall call) {
        String url = call.getString("url");
        if (url == null || !(url.startsWith("https://") || url.startsWith("http://"))) {
            call.reject("failed", "failed");
            return;
        }
        if (pending != null) {
            pending.reject("cancelled", "cancelled");
            pending = null;
        }
        Intent intent = new Intent(Intent.ACTION_VIEW, Uri.parse(url));
        intent.addCategory(Intent.CATEGORY_BROWSABLE);
        intent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        try {
            away = false;
            pending = call;
            getActivity().startActivity(intent);
        } catch (ActivityNotFoundException e) {
            pending = null;
            call.reject("failed", "failed", e);
        }
    }

    @Override
    protected void handleOnNewIntent(Intent intent) {
        super.handleOnNewIntent(intent);
        Uri data = intent != null ? intent.getData() : null;
        if (data == null || !SCHEME.equals(data.getScheme()) || !HOST.equals(data.getHost())) {
            return;
        }
        PluginCall call = pending;
        pending = null;
        if (call == null) {
            return;   // aplikace mezitím spadla nebo běží znovu: stránka nic nečeká
        }
        JSObject res = new JSObject();
        res.put("url", data.toString());
        call.resolve(res);
    }

    @Override
    protected void handleOnPause() {
        super.handleOnPause();
        if (pending != null) {
            away = true;
        }
    }

    @Override
    protected void handleOnResume() {
        super.handleOnResume();
        if (pending == null || !away) {
            return;
        }
        // Návrat s adresou přijde přes onNewIntent těsně před onResume;
        // s malou rezervou počkáme, jestli nedorazí.
        final PluginCall call = pending;
        main.postDelayed(() -> {
            if (pending == call) {
                pending = null;
                call.reject("cancelled", "cancelled");
            }
        }, 800);
    }
}
