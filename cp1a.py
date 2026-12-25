import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/java/com/cyberpunk/launcher/CyberpunkLauncherActivity.java')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''package com.cyberpunk.launcher;
import android.Manifest;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.text.TextUtils;
import android.view.View;
import android.widget.AdapterView;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.List;
import com.termux.R;
import com.termux.app.TermuxActivity;
public class CyberpunkLauncherActivity extends AppCompatActivity {
    static final String PREFS = "cp_launcher";
    static final String DEFAULT_WINE = "wine-9.3-vanilla-wow64";
    static final String[] WINE_PKGS = {DEFAULT_WINE, "wine-9.2-vanilla-wow64", "wine-9.1-vanilla-wow64", "wine-9.0-staging-wow64", "wine-8.18-staging-wow64", "wine-8.18-vanilla-wow64", "wine-ge-custom-8-25"};
    static final String[] WINE_LABELS = {"Wine 9.3 vanilla wow64 (по умолчанию)", "Wine 9.2 vanilla wow64", "Wine 9.1 vanilla wow64", "Wine 9.0 staging wow64", "Wine 8.18 staging wow64", "Wine 8.18 vanilla wow64", "Wine GE-Custom 8-25"};
    static final String[] RAW_SCRIPTS = {"cp_containers", "cp_mobox_install", "cp_wine_install", "cp_graphics", "cp_launch"};
    TextView statusText;
    TextView gamePathText;
    Spinner spContainer;
    SharedPreferences prefs;
    @Override
    protected void onCreate(Bundle s) {
        super.onCreate(s);
        setContentView(R.layout.activity_cp_launcher);
        statusText = findViewById(R.id.CpStatus);
        gamePathText = findViewById(R.id.CpGamePath);
        spContainer = findViewById(R.id.CpSpinnerContainer);
        prefs = getSharedPreferences(PREFS, MODE_PRIVATE);
        ensureScripts(this);
        findViewById(R.id.CpBtnNewContainer).setOnClickListener(v -> newContainerDialog());
        findViewById(R.id.CpBtnDelContainer).setOnClickListener(v -> deleteContainerDialog());
        findViewById(R.id.CpBtnPickExe).setOnClickListener(v -> pickExe());
        findViewById(R.id.CpBtnSettings).setOnClickListener(v -> startActivity(new Intent(this, CpSettingsActivity.class)));
        findViewById(R.id.CpBtnMobox).setOnClickListener(v -> runScript("cp_mobox_install.sh", new String[]{}));
        findViewById(R.id.CpBtnStart).setOnClickListener(v -> startMoboxMenu());
        findViewById(R.id.CpBtnPlay).setOnClickListener(v -> play());
        findViewById(R.id.CpBtnTerm).setOnClickListener(v -> startActivity(new Intent(this, TermuxActivity.class)));
        refreshContainers();
        refreshGamePath();
        refreshStatus();
        writeWineConf(this, false);
    }
    public static String prefixOf(android.content.Context c) {
        return c.getApplicationInfo().dataDir + "/files/usr";
    }
    public static String homeOf(android.content.Context c) {
        return c.getApplicationInfo().dataDir + "/files/home";
    }
    public static SharedPreferences prefsOf(android.content.Context c) {
        return c.getSharedPreferences(PREFS, MODE_PRIVATE);
    }
    public static void ensureScripts(android.content.Context c) {
        File dir = new File(homeOf(c) + "/.cp_launcher");
        dir.mkdirs();
        for (String n : RAW_SCRIPTS) {
            try {
                int rid = R.raw.class.getField(n).getInt(null);
                InputStream in = c.getResources().openRawResource(rid);
                File out = new File(dir, n + ".sh");
                OutputStream os = new FileOutputStream(out);
                byte[] buf = new byte[4096];
                int k;
                while ((k = in.read(buf)) > 0) os.write(buf, 0, k);
                os.close();
                in.close();
            } catch (Exception e) {
                Toast.makeText(c, "Ошибка копирования скриптов: " + e.getMessage(), Toast.LENGTH_LONG).show();
            }
        }
    }
    public static void runScript(android.content.Context c, String script, String[] args) {
        File bash = new File(c.getApplicationInfo().dataDir + "/files/usr/bin/bash");
        if (!bash.exists()) {
            Toast.makeText(c, "Сначала открой ТЕРМИНАЛ — Termux установит базовую систему (нужен интернет)", Toast.LENGTH_LONG).show();
            return;
        }
        String[] argv = new String[args.length + 1];
        argv[0] = homeOf(c) + "/.cp_launcher/" + script;
        for (int i = 0; i < args.length; i++) argv[i + 1] = args[i];
        Intent i2 = new Intent();
        i2.setClassName(c.getPackageName(), "com.termux.app.RunCommandService");
        i2.setAction("com.termux.RUN_COMMAND");
        i2.putExtra("com.termux.RUN_COMMAND_PATH", bash.getAbsolutePath());
        i2.putExtra("com.termux.RUN_COMMAND_ARGUMENTS", argv);
        i2.putExtra("com.termux.RUN_COMMAND_WORKDIR", homeOf(c));
        i2.putExtra("com.termux.RUN_COMMAND_BACKGROUND", false);
        try {
            c.startService(i2);
        } catch (Exception e) {
            Toast.makeText(c, "Не удалось запустить команду: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }
    List<String> containerList() {
        List<String> out = new ArrayList<>();
        String joined = prefs.getString("containers", "");
        if (joined != null && !joined.isEmpty()) {
            for (String n : joined.split("[|]")) out.add(n);
        }
        return out;
    }
    void saveContainers(List<String> l) {
        prefs.edit().putString("containers", TextUtils.join("|", l)).apply();
    }
    String activeContainer() {
        return prefs.getString("active", "");
    }
    String activeExe() {
        return prefs.getString("exe_" + activeContainer(), "");
    }
    static void addLine(StringBuilder sb, String s) {
        if (sb.length() > 0) sb.append((char)10);
        sb.append(s);
    }
    public static void writeWineConf(android.content.Context c, boolean toast) {
        SharedPreferences p = prefsOf(c);
        File confDir = new File(prefixOf(c) + "/glibc/opt/conf");
        if (!confDir.exists()) {
            if (toast) Toast.makeText(c, "Mobox ещё не установлен — выбор применится после установки", Toast.LENGTH_LONG).show();
            return;
        }
        StringBuilder sb = new StringBuilder();
        addLine(sb, "export WINE_PATH=$PREFIX/glibc/" + p.getString("wine", DEFAULT_WINE));
        String act = p.getString("active", "");
        if (act.isEmpty()) addLine(sb, "export WINEPREFIX=$WINE_PATH/.wine");
        else addLine(sb, "export WINEPREFIX=$PREFIX/glibc/opt/containers/" + act);
        try {
            FileOutputStream fo = new FileOutputStream(new File(confDir, "wine_path.conf"));
            fo.write(sb.toString().getBytes("UTF-8"));
            fo.close();
            if (toast) Toast.makeText(c, "Применено: контейнер " + (act.isEmpty() ? "общий" : act), Toast.LENGTH_SHORT).show();
        } catch (Exception e) {
            Toast.makeText(c, "Не удалось записать конфиг Mobox", Toast.LENGTH_LONG).show();
        }
    }
    void refreshContainers() {
        List<String> list = containerList();
        List<String> labels = new ArrayList<>();
        labels.add("Общий (Mobox по умолчанию)");
        for (String n : list) labels.add("Контейнер: " + n);
        ArrayAdapter<String> a = new ArrayAdapter<>(this, android.R.layout.simple_spinner_item, labels);
        a.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        spContainer.setAdapter(a);
        String act = activeContainer();
        spContainer.setSelection(act.isEmpty() ? 0 : list.indexOf(act) + 1);
        spContainer.setOnItemSelectedListener(new AdapterView.OnItemSelectedListener() {
''')
        
f.close()
print('part1 ok')
