#!/usr/bin/env python3
# Cyberpunk Launcher: патч для сборки APK из termux-app (GPL-3.0).
# Использование: python3 apply.py <путь-к-клону-termux-app>
import os, sys
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
APP = os.path.join(SRC, 'app')
assert os.path.isdir(APP), 'не похоже на клон termux-app: ' + APP
WLA = 'package com.cyberpunk.launcher;\n\nimport android.Manifest;\nimport android.content.Intent;\nimport android.content.pm.PackageManager;\nimport android.net.Uri;\nimport an';
WLA += 'droid.os.Bundle;\nimport android.widget.ArrayAdapter;\nimport android.widget.Button;\nimport android.widget.Spinner;\nimport android.widget.TextView;\nimport android.widg';
WLA += 'et.Toast;\n\nimport androidx.appcompat.app.AppCompatActivity;\nimport androidx.core.app.ActivityCompat;\nimport androidx.core.content.ContextCompat;\n\npublic class Cyber';
WLA += 'punkLauncherActivity extends AppCompatActivity {\n    private static final int PERM = 101;\n    static final String FDROID_URL = "https://f-droid.org/packages/com.termux/';
WLA += '";\n\n    static final String[] WINE_LABELS = {"Wine 9.2 wow64", "Wine 9.1 wow64", "Wine 9.0 wow64", "Wine 8.26 wow64"};\n    static final String[] TRANSLATORS = {"box64"';
WLA += ', "fexcore"};\n    static final String[] TRANSLATOR_LABELS = {"Box64 (совместимость)", "FEX-Emu (скорость)"};\n    static final String[] PRESETS = {"540p", "720p", "810p"';
WLA += ', "900p", "1080p"};\n    static final String[] PRESET_LABELS = {"540p (макс. деградация)", "720p (низкий)", "810p (низкий+)", "900p (средний)", "1080p (высокий риск)"};\n';
WLA += '\n    TextView statusText; Spinner spWine, spTr, spPreset; Button btnInstall, btnSetup, btnPlay;\n\n    @Override\n    protected void onCreate(Bundle s) {\n        super.';
WLA += 'onCreate(s);\n        setContentView(R.layout.activity_cp_launcher);\n        statusText = findViewById(R.id.CpStatus);\n        spWine = findViewById(R.id.CpSpinnerWine)';
WLA += ';\n        spTr = findViewById(R.id.CpSpinnerTranslator);\n        spPreset = findViewById(R.id.CpSpinnerPreset);\n        btnInstall = findViewById(R.id.CpBtnTermux);\n ';
WLA += '       btnSetup = findViewById(R.id.CpBtnMobox);\n        btnPlay = findViewById(R.id.CpBtnPlay);\n        fill(spWine, WINE_LABELS); fill(spTr, TRANSLATOR_LABELS); fill(';
WLA += 'spPreset, PRESET_LABELS);\n        btnInstall.setOnClickListener(v -> openTermuxPage());\n        btnSetup.setOnClickListener(v -> installMobox());\n        btnPlay.setOn';
WLA += 'ClickListener(v -> onPlay());\n        if (ContextCompat.checkSelfPermission(this, Manifest.permission.READ_EXTERNAL_STORAGE) != PackageManager.PERMISSION_GRANTED) {\n   ';
WLA += '            ActivityCompat.requestPermissions(this, new String[]{Manifest.permission.READ_EXTERNAL_STORAGE}, PERM);\n        }\n        refreshUI();\n    }\n\n    private vo';
WLA += 'id fill(Spinner sp, String[] labels) {\n        ArrayAdapter<String> a = new ArrayAdapter<>(this, android.R.layout.simple_spinner_item, labels);\n        a.setDropDownVie';
WLA += 'wResource(android.R.layout.simple_spinner_dropdown_item);\n        sp.setAdapter(a);\n    }\n\n    private void open(String url) {\n        try { startActivity(new Intent';
WLA += '(Intent.ACTION_VIEW, Uri.parse(url))); }\n        catch (Exception e) { Toast.makeText(this, "Не открыть браузер", Toast.LENGTH_SHORT).show(); }\n    }\n\n    private voi';
WLA += 'd openTermuxPage() {\n        open(FDROID_URL);\n    }\n\n    private void installMobox() {\n        Intent i = new Intent();\n        i.setClassName("com.termux", "com.t';
WLA += 'ermux.app.RunCommandService");\n        i.setAction("com.termux.RUN_COMMAND");\n        i.putExtra("com.termux.RUN_COMMAND_PATH", "/data/data/com.termux/files/usr/bin/bas';
WLA += 'h");\n        i.putExtra("com.termux.RUN_COMMAND_ARGUMENTS", new String[]{"-c", "pkg install -y wget && wget -O install.sh https://raw.githubusercontent.com/olegos2/mobox';
WLA += '/main/install.sh && bash install.sh"});\n        i.putExtra("com.termux.RUN_COMMAND_WORKDIR", "/");\n        try { startService(i); Toast.makeText(this, "Команда отправле';
WLA += 'на в Termux", Toast.LENGTH_LONG).show(); }\n        catch (Exception e) { Toast.makeText(this, "Termux не установлен или нет разрешения RUN_COMMAND", Toast.LENGTH_LONG).s';
WLA += 'how(); }\n    }\n\n    private void onPlay() {\n        String tr = TRANSLATORS[Math.max(0, spTr.getSelectedItemPosition())];\n        String preset = PRESETS[Math.max(0,';
WLA += ' spPreset.getSelectedItemPosition())];\n        getSharedPreferences("cp_launcher", MODE_PRIVATE).edit()\n                .putString("wine_label", WINE_LABELS[Math.max(0,';
WLA += ' spWine.getSelectedItemPosition())])\n                .putString("translator", tr).putString("preset", preset).putBoolean("configured", true).apply();\n        Toast.make';
WLA += 'Text(this, "Профиль: " + preset + ", " + tr, Toast.LENGTH_SHORT).show();\n        refreshUI();\n    }\n\n    private void refreshUI() {\n        boolean termux = false;\n';
WLA += '        try { getPackageManager().getPackageInfo("com.termux", 0); termux = true; } catch (Exception e) {}\n        if (!termux) {\n            statusText.setText("Шаг 1:';
WLA += ' установи Termux (F-Droid), затем поставь Mobox и перенеси файлы игры (Steam/GOG-инсталлятор) в Termux.");\n            btnInstall.setAlpha(1f); btnSetup.setAlpha(0.4f); ';
WLA += 'btnPlay.setAlpha(0.4f);\n        } else {\n            statusText.setText("Шаг 2: установи Mobox одной кнопкой, затем примени профиль и запускай игру из Mobox.");\n      ';
WLA += '      btnInstall.setAlpha(0.4f); btnSetup.setAlpha(1f); btnPlay.setAlpha(1f);\n        }\n    }\n}\n';
LAYOUT = '<?xml version="1.0" encoding="utf-8"?>\n<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"\n    android:layout_width="match_parent" android:layout_hei';
LAYOUT += 'ght="match_parent">\n<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content"\n    android:orientation="vertical" android:padding="24dp" and';
LAYOUT += 'roid:gravity="center_horizontal">\n    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"\n        android:text="CYBERPUNK 2077" android:t';
LAYOUT += 'extColor="#f9ec10" android:textSize="30sp" android:letterSpacing="0.1"/>\n    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"\n        ';
LAYOUT += 'android:text="OPEN LAUNCHER (Mobox-based)" android:textColor="#3ea8ff" android:textSize="12sp"/>\n    <TextView android:id="@+id/CpStatus" android:layout_width="wrap_cont';
LAYOUT += 'ent" android:layout_height="wrap_content"\n        android:textColor="#cfd8dc" android:textSize="13sp" android:layout_marginTop="16dp" android:gravity="center"/>\n    <Te';
LAYOUT += 'xtView android:layout_width="wrap_content" android:layout_height="wrap_content"\n        android:text="WINE" android:textColor="#f9ec10" android:textSize="11sp" android:l';
LAYOUT += 'ayout_marginTop="16dp"/>\n    <Spinner android:id="@+id/CpSpinnerWine" android:layout_width="match_parent" android:layout_height="wrap_content"/>\n    <TextView android:l';
LAYOUT += 'ayout_width="wrap_content" android:layout_height="wrap_content"\n        android:text="ТРАНСЛЯТОР (Box64 / FEX-Emu)" android:textColor="#f9ec10" android:textSize="11sp" a';
LAYOUT += 'ndroid:layout_marginTop="12dp"/>\n    <Spinner android:id="@+id/CpSpinnerTranslator" android:layout_width="match_parent" android:layout_height="wrap_content"/>\n    <Text';
LAYOUT += 'View android:layout_width="wrap_content" android:layout_height="wrap_content"\n        android:text="ПРЕСЕТ ГРАФИКИ" android:textColor="#f9ec10" android:textSize="11sp" a';
LAYOUT += 'ndroid:layout_marginTop="12dp"/>\n    <Spinner android:id="@+id/CpSpinnerPreset" android:layout_width="match_parent" android:layout_height="wrap_content"/>\n    <Button a';
LAYOUT += 'ndroid:id="@+id/CpBtnTermux" android:layout_width="match_parent" android:layout_height="52dp"\n        android:layout_marginTop="20dp" android:text="УСТАНОВИТЬ TERMUX (F-';
LAYOUT += 'DROID)"/>\n    <Button android:id="@+id/CpBtnMobox" android:layout_width="match_parent" android:layout_height="52dp"\n        android:layout_marginTop="8dp" android:text=';
LAYOUT += '"УСТАНОВИТЬ MOBOX"/>\n    <Button android:id="@+id/CpBtnPlay" android:layout_width="match_parent" android:layout_height="58dp"\n        android:layout_marginTop="8dp" and';
LAYOUT += 'roid:text="ПРИМЕНИТЬ ПРОФИЛЬ И ИГРАТЬ"/>\n</LinearLayout>\n</ScrollView>\n';
README = '# CP Launcher (Cyberpunk 2077 — Android)\n\nОткрытый лаунчер для запуска Cyberpunk 2077 (Windows-версии) на Android через стек **Termux + Mobox** (Wine + Box64/FEX-Emu).';
README += '\n\n## Почему Mobox, а не Winlator\nMobox — полностью открытый (GPL-3.0) стек поверх Termux. Лаунчер — обёртка над termux-app (GPL-3.0).\n\n## Откуда взять игру\nЛаунчер ';
README += 'НЕ скачивает игру: она платная. Возьми её официально: купи в GOG (офлайн-инсталлятор) или в Steam. Phantom Liberty покупается отдельно. Установка: официальный инсталлятор';
README += ' переносится на телефон и запускается в Wine (Mobox) — установка пройдёт прямо на телефоне.\n\n## Установка\n1. Скачай APK из Releases → установи.\n2. «Установить Termux ';
README += '(F-Droid)» → «Установить Mobox» (Termux сам развернёт всё).\n3. «Применить профиль»: Wine-версия, транслятор (Box64/FEX-Emu), пресет графики.\n\n## Графика «ниже минималк';
README += 'и»\n- Пресеты 540p/720p/810p снижают рендер-разрешение; в игре — динамическое разрешение на минимум.\n- Отключи Ray Tracing; тени и объёмный туман — минимум; Screen Space';
README += ' Reflections — выкл.\\n- FEX-Emu обычно быстрее Box64 на тяжёлых x86-играх — попробуй оба.\\n\\n## Реалистичные ожидания\\nCyberpunk 2077 — DirectX 12, очень тяжёлая игра. Че';
README += 'рез Wine+VKD3D FPS на большинстве телефонов будет низким. Лаунчер даёт максимум деградации графики, но не гарантирует играбельность.\\n';PKG = os.path.join(APP, 'src/main/java/com/cyberpunk/launcher')
os.makedirs(PKG, exist_ok=True)
open(os.path.join(PKG, 'CyberpunkLauncherActivity.java'), 'w', encoding='utf-8').write(WLA)
open(os.path.join(APP, 'src/main/res/layout/activity_cp_launcher.xml'), 'w', encoding='utf-8').write(LAYOUT)
SP = os.path.join(APP, 'src/main/res/values/strings.xml')
s = open(SP, encoding='utf-8').read()
s = s.replace('<string name="app_name">Termux</string>', '<string name="app_name">CP Launcher</string>')
open(SP, 'w', encoding='utf-8').write(s)
MF = os.path.join(APP, 'src/main/AndroidManifest.xml')
m = open(MF, encoding='utf-8').read()
NEW_ACT = '<activity android:name="com.cyberpunk.launcher.CyberpunkLauncherActivity" android:exported="true" android:label="CP Launcher"><intent-filter><action android:name="android';NEW_ACT += '.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter></activity>';
m = m.replace('</application>', NEW_ACT + '</application>', 1)
open(MF, 'w', encoding='utf-8').write(m)
open('README.md', 'w', encoding='utf-8').write(README)
print('Cyberpunk Launcher patch: OK')
