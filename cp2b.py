import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/java/com/cyberpunk/launcher/CpSettingsActivity.java')
pass
f = open(p, 'a', encoding='utf-8')
f.write('''        File dir = new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/opt/conf");
        dir.mkdirs();
        try {
            FileOutputStream fo = new FileOutputStream(new File(dir, name));
            fo.write(content.getBytes("UTF-8"));
            fo.close();
        } catch (Exception ex) {
            Toast.makeText(this, "Ошибка записи " + name, Toast.LENGTH_SHORT).show();
        }
    }
    void writeDynPreset(int preset) {
        File dir = new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/opt/conf/dynarec");
        dir.mkdirs();
        if (preset < 1 || preset > DYN_PRESETS.length) return;
        String[] entries = DYN_PRESETS[preset - 1];
        for (String entry : entries) {
            String[] parts = entry.split("[|]", 2);
            writeRawConf(dir, parts[0], parts[1]);
        }
        StringBuilder sb = new StringBuilder();
        addLine(sb, "export DYNAREC_SETTINGS_SCRIPT=2");
        addLine(sb, "export DYNAREC_CURRENT_PRESET=" + preset);
        try {
            FileOutputStream fo = new FileOutputStream(new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/opt/conf", "dynarec_preset.conf"));
            fo.write(sb.toString().getBytes("UTF-8"));
            fo.close();
        } catch (Exception ex) {
            Toast.makeText(this, "Ошибка записи dynarec_preset.conf", Toast.LENGTH_SHORT).show();
        }
    }
    void writeRawConf(File dir, String name, String content) {
        try {
            FileOutputStream fo = new FileOutputStream(new File(dir, name));
            fo.write(content.getBytes("UTF-8"));
            fo.close();
        } catch (Exception ex) {}
    }
    void writeDxvk(String feat, int fps) {
        File f = new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/opt/dxvk.conf");
        if (!f.exists()) return;
        List<String> lines = new ArrayList<>();
        try {
            BufferedReader r = new BufferedReader(new FileReader(f));
            String l;
            while ((l = r.readLine()) != null) lines.add(l);
            r.close();
        } catch (Exception ex) {
            return;
        }
        for (int i = 0; i < lines.size(); i++) {
            String l = lines.get(i);
            if (l.startsWith("d3d11.maxFeatureLevel")) lines.set(i, "d3d11.maxFeatureLevel = " + feat);
            if (l.startsWith("dxgi.maxFrameRate")) lines.set(i, "dxgi.maxFrameRate = " + fps);
        }
        try {
            FileOutputStream fo = new FileOutputStream(f);
            for (int i = 0; i < lines.size(); i++) {
                addLine2(fo, lines.get(i));
            }
            fo.close();
        } catch (Exception ex) {
            Toast.makeText(this, "Ошибка записи dxvk.conf", Toast.LENGTH_SHORT).show();
        }
    }
    void addLine2(FileOutputStream fo, String s) throws Exception {
        fo.write((s + (char)10).getBytes("UTF-8"));
    }
    void installWine() {
        String wine = CyberpunkLauncherActivity.WINE_PKGS[spWine.getSelectedItemPosition()];
        File dir = new File(CyberpunkLauncherActivity.prefixOf(this) + "/glibc/" + wine);
        if (dir.exists()) {
            Toast.makeText(this, "Это Wine уже установлен", Toast.LENGTH_SHORT).show();
            return;
        }
        CyberpunkLauncherActivity.ensureScripts(this);
        CyberpunkLauncherActivity.runScript(this, "cp_wine_install.sh", new String[]{wine});
    }
    void openMoboxMenu() {
        File m = new File(CyberpunkLauncherActivity.prefixOf(this) + "/bin/mobox");
        if (!m.exists()) {
            Toast.makeText(this, "Сначала установи Mobox", Toast.LENGTH_SHORT).show();
            return;
        }
        Intent i2 = new Intent();
        i2.setClassName(getPackageName(), "com.termux.app.RunCommandService");
        i2.setAction("com.termux.RUN_COMMAND");
        i2.putExtra("com.termux.RUN_COMMAND_PATH", m.getAbsolutePath());
        i2.putExtra("com.termux.RUN_COMMAND_ARGUMENTS", new String[]{});
        i2.putExtra("com.termux.RUN_COMMAND_WORKDIR", CyberpunkLauncherActivity.homeOf(this));
        i2.putExtra("com.termux.RUN_COMMAND_BACKGROUND", false);
        try {
            startService(i2);
        } catch (Exception e) {
            Toast.makeText(this, "Не удалось открыть меню: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }
    void applyGraphics() {
        CyberpunkLauncherActivity.ensureScripts(this);
        CyberpunkLauncherActivity.runScript(this, "cp_graphics.sh", new String[]{"low"});
        Toast.makeText(this, "Команда отправлена в терминал. Смотри вывод там", Toast.LENGTH_LONG).show();
    }
    void removeGraphics() {
        CyberpunkLauncherActivity.ensureScripts(this);
        CyberpunkLauncherActivity.runScript(this, "cp_graphics.sh", new String[]{"off"});
        Toast.makeText(this, "Команда отправлена в терминал. Смотри вывод там", Toast.LENGTH_LONG).show();
    }
}
''')
f.close()
print('part2 ok')
