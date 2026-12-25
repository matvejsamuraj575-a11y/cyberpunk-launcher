import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/java/com/cyberpunk/launcher/CpSettingsActivity.java')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''package com.cyberpunk.launcher;
import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.widget.ArrayAdapter;
import android.widget.Button;
import android.widget.CheckBox;
import android.widget.Spinner;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.List;
import com.termux.R;
public class CpSettingsActivity extends AppCompatActivity {
    static final String[] DYN_LABELS = {"1 - макс. совместимость (медленно)", "2 - по умолчанию + совместимость", "3 - по умолчанию", "4 - производительность"};
    static final String[] FEAT_LABELS = {"12_1 (максимум)", "11_1", "11_0", "10_1", "10_0", "9_3 (сильное понижение)", "9_2", "9_1"};
    static final String[] FEAT_VALS = {"12_1", "11_1", "11_0", "10_1", "10_0", "9_3", "9_2", "9_1"};
    static final String[] FPS_LABELS = {"Без лимита", "30 FPS", "45 FPS", "60 FPS"};
    static final int[] FPS_VALS = {0, 30, 45, 60};
    static final String[] WSI_LABELS = {"mailbox (быстрее)", "fifo (совместимость)"};
    static final String[] PRESET_LABELS = {"540p - макс. понижение", "720p - низкий", "810p - низкий+", "900p - средний", "1080p - нативный"};
    static final String[] PRESET_VALS = {"960x540", "1280x720", "1440x810", "1600x900", "1920x1080"};
    static final String[][] DYN_PRESETS = {
        {"bigblock.conf|export BOX64_DYNAREC_BIGBLOCK=0", "aligned_atomics.conf|unset BOX64_DYNAREC_ALIGNED_ATOMICS", "x87double.conf|export BOX64_DYNAREC_X87DOUBLE=1", "fastnan.conf|export BOX64_DYNAREC_FASTNAN=0", "fastround.conf|export BOX64_DYNAREC_FASTROUND=0", "safeflags.conf|export BOX64_DYNAREC_SAFEFLAGS=2", "strongmem.conf|export BOX64_DYNAREC_STRONGMEM=3", "wait.conf|export BOX64_DYNAREC_WAIT=1", "callret.conf|export BOX64_DYNAREC_CALLRET=0", "ignoreint3.conf|unset BOX64_IGNOREINT3"},
        {"bigblock.conf|export BOX64_DYNAREC_BIGBLOCK=2", "aligned_atomics.conf|unset BOX64_DYNAREC_ALIGNED_ATOMICS", "x87double.conf|unset BOX64_DYNAREC_X87DOUBLE", "fastnan.conf|export BOX64_DYNAREC_FASTNAN=0", "fastround.conf|unset BOX64_DYNAREC_FASTROUND", "safeflags.conf|export BOX64_DYNAREC_SAFEFLAGS=2", "strongmem.conf|export BOX64_DYNAREC_STRONGMEM=2", "wait.conf|unset BOX64_DYNAREC_WAIT", "callret.conf|export BOX64_DYNAREC_CALLRET=0", "ignoreint3.conf|unset BOX64_IGNOREINT3"},
        {"bigblock.conf|export BOX64_DYNAREC_BIGBLOCK=2", "aligned_atomics.conf|unset BOX64_DYNAREC_ALIGNED_ATOMICS", "x87double.conf|unset BOX64_DYNAREC_X87DOUBLE", "fastnan.conf|unset BOX64_DYNAREC_FASTNAN", "fastround.conf|unset BOX64_DYNAREC_FASTROUND", "safeflags.conf|unset BOX64_DYNAREC_SAFEFLAGS", "strongmem.conf|unset BOX64_DYNAREC_STRONGMEM", "wait.conf|unset BOX64_DYNAREC_WAIT", "callret.conf|export BOX64_DYNAREC_CALLRET=0", "ignoreint3.conf|unset BOX64_IGNOREINT3"},
        {"bigblock.conf|export BOX64_DYNAREC_BIGBLOCK=2", "aligned_atomics.conf|unset BOX64_DYNAREC_ALIGNED_ATOMICS", "x87double.conf|unset BOX64_DYNAREC_X87DOUBLE", "fastnan.conf|unset BOX64_DYNAREC_FASTNAN", "fastround.conf|unset BOX64_DYNAREC_FASTROUND", "safeflags.conf|export BOX64_DYNAREC_SAFEFLAGS=0", "strongmem.conf|unset BOX64_DYNAREC_STRONGMEM", "wait.conf|unset BOX64_DYNAREC_WAIT", "callret.conf|export BOX64_DYNAREC_CALLRET=0", "ignoreint3.conf|unset BOX64_IGNOREINT3"}
    };
    Spinner spWine, spDyn, spFeat, spFps, spWsi, spPreset;
    CheckBox chkEsync, chkDebug;
    SharedPreferences prefs;
    @Override
    protected void onCreate(Bundle s) {
        super.onCreate(s);
        setContentView(R.layout.activity_cp_settings);
        prefs = CyberpunkLauncherActivity.prefsOf(this);
        spWine = findViewById(R.id.StSpinnerWine);
        spDyn = findViewById(R.id.StSpinnerDyn);
        spFeat = findViewById(R.id.StSpinnerFeat);
        spFps = findViewById(R.id.StSpinnerFps);
        spWsi = findViewById(R.id.StSpinnerWsi);
        spPreset = findViewById(R.id.StSpinnerPreset);
        chkEsync = findViewById(R.id.StChkEsync);
        chkDebug = findViewById(R.id.StChkDebug);
        fill(spWine, CyberpunkLauncherActivity.WINE_LABELS, indexOf(CyberpunkLauncherActivity.WINE_PKGS, prefs.getString("wine", CyberpunkLauncherActivity.DEFAULT_WINE)));
        fill(spDyn, DYN_LABELS, prefs.getInt("dyn", 4) - 1);
        int fi = prefs.getInt("feat", -1);
        fill(spFeat, FEAT_LABELS, fi < 0 ? 0 : fi);
        fill(spFps, FPS_LABELS, prefs.getInt("fps", 0) == 0 ? 0 : fpsIndex(prefs.getInt("fps", 0)));
        fill(spWsi, WSI_LABELS, prefs.getString("wsi", "mailbox").equals("fifo") ? 1 : 0);
        fill(spPreset, PRESET_LABELS, prefs.getInt("preset", 1));
        chkEsync.setChecked(prefs.getInt("esync", 1) == 1);
        chkDebug.setChecked(prefs.getInt("debug", 0) == 1);
        findViewById(R.id.StBtnSave).setOnClickListener(v -> applyAll());
        findViewById(R.id.StBtnInstallWine).setOnClickListener(v -> installWine());
        findViewById(R.id.StBtnMobox).setOnClickListener(v -> openMoboxMenu());
        findViewById(R.id.StBtnGraphics).setOnClickListener(v -> applyGraphics());
        findViewById(R.id.StBtnGraphicsOff).setOnClickListener(v -> removeGraphics());
        findViewById(R.id.StBtnBack).setOnClickListener(v -> finish());
        findViewById(R.id.StBtnWineConf).setOnClickListener(v -> {
            prefs.edit().putString("wine", CyberpunkLauncherActivity.WINE_PKGS[spWine.getSelectedItemPosition()]).apply();
            CyberpunkLauncherActivity.writeWineConf(this, true);
        });
    }
    static int fpsIndex(int v) {
        for (int i = 0; i < FPS_VALS.length; i++) if (FPS_VALS[i] == v) return i;
        return 0;
    }
    static int indexOf(String[] a, String s) {
        for (int i = 0; i < a.length; i++) if (a[i].equals(s)) return i;
        return 0;
    }
    void fill(Spinner sp, String[] labels, int sel) {
        ArrayAdapter<String> a = new ArrayAdapter<>(this, android.R.layout.simple_spinner_item, labels);
        a.setDropDownViewResource(android.R.layout.simple_spinner_dropdown_item);
        sp.setAdapter(a);
        if (sel >= 0 && sel < labels.length) sp.setSelection(sel);
    }
    void applyAll() {
        String wine = CyberpunkLauncherActivity.WINE_PKGS[spWine.getSelectedItemPosition()];
        int dyn = spDyn.getSelectedItemPosition() + 1;
        String feat = FEAT_VALS[spFeat.getSelectedItemPosition()];
        int fps = FPS_VALS[spFps.getSelectedItemPosition()];
        String wsi = spWsi.getSelectedItemPosition() == 1 ? "fifo" : "mailbox";
        int esync = chkEsync.isChecked() ? 1 : 0;
        int debug = chkDebug.isChecked() ? 1 : 0;
        int preset = spPreset.getSelectedItemPosition();
        SharedPreferences.Editor e = prefs.edit();
        File confDir = new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/opt/conf");
        if (!confDir.exists()) {
            Toast.makeText(this, "Mobox ещё не установлен — сначала установи его", Toast.LENGTH_LONG).show();
            return;
        }
        e.putString("wine", wine);
        e.putInt("dyn", dyn);
        e.putInt("feat", spFeat.getSelectedItemPosition());
        e.putInt("fps", fps);
        e.putString("wsi", wsi);
        e.putInt("esync", esync);
        e.putInt("debug", debug);
        e.putInt("preset", preset);
        e.apply();
        writeDynPreset(dyn);
        writeDxvk(feat, fps);
        writeSingle("wsi_present.conf", "export MESA_VK_WSI_PRESENT_MODE=" + wsi);
        writeSingle("wineesync.conf", esync == 1 ? "export WINEESYNC=1" : "unset WINEESYNC");
        writeSingle("debug.conf", "export DEBUG_MODE=" + debug);
        writeSingle("last-resolution.conf", PRESET_VALS[preset]);
        CyberpunkLauncherActivity.writeWineConf(this, false);
        Toast.makeText(this, "Сохранено. Изменения применятся при следующем запуске Wine", Toast.LENGTH_LONG).show();
    }
    static void addLine(StringBuilder sb, String s) {
        if (sb.length() > 0) sb.append((char)10);
        sb.append(s);
    }
    void writeSingle(String name, String content) {
''')
f.close()
print('part1 ok')
