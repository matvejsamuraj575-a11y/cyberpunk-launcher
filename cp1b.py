import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/java/com/cyberpunk/launcher/CyberpunkLauncherActivity.java')
pass
f = open(p, 'a', encoding='utf-8')
f.write('''            public void onItemSelected(AdapterView<?> p, View v2, int pos, long id) {
                List<String> l2 = containerList();
                String sel = pos == 0 ? "" : l2.get(pos - 1);
                if (!sel.equals(activeContainer())) {
                    prefs.edit().putString("active", sel).apply();
                    writeWineConf(CyberpunkLauncherActivity.this, true);
                    refreshGamePath();
                    refreshStatus();
                }
            }
            public void onNothingSelected(AdapterView<?> p) {}
        });
    }
    void refreshGamePath() {
        String exe = activeExe();
        gamePathText.setText(exe.isEmpty() ? "Игра: не выбрана" : "Игра: " + exe);
    }
    void refreshStatus() {
        boolean bash = new File(getApplicationInfo().dataDir + "/files/usr/bin/bash").exists();
        boolean mobox = new File(prefixOf(this) + "/glibc/opt/scripts/mobox_menu").exists();
        String act = activeContainer();
        if (!bash) statusText.setText("Шаг 0: открой ТЕРМИНАЛ один раз — Termux сам поставит базовую систему (нужен интернет).");
        else if (!mobox) statusText.setText("Шаг 1: нажми УСТАНОВИТЬ MOBOX. В терминале выбери 2 (wow64), отвечай Y и дай доступ к хранилищу.");
        else statusText.setText("Готово. Контейнер: " + (act.isEmpty() ? "общий" : act) + " - Wine: " + prefs.getString("wine", DEFAULT_WINE) + ". В приложении Termux:X11 выстави режим exact и разрешение из пресета графики.");
    }
    void newContainerDialog() {
        final EditText et = new EditText(this);
        et.setHint("имя латиницей, например potok2");
        new AlertDialog.Builder(this)
            .setTitle("Новый контейнер")
            .setMessage("Контейнер = отдельная копия Wine-окружения: своя папка игр и свои настройки. Будет создан из текущего.")
            .setView(et)
            .setPositiveButton("Создать", (d, w) -> {
                String n = et.getText().toString().trim().replaceAll("[^A-Za-z0-9_]", "");
                if (n.isEmpty()) {
                    Toast.makeText(this, "Имя пустое", Toast.LENGTH_SHORT).show();
                    return;
                }
                List<String> l = containerList();
                if (l.contains(n)) {
                    Toast.makeText(this, "Такой контейнер уже есть", Toast.LENGTH_SHORT).show();
                    return;
                }
                l.add(n);
                saveContainers(l);
                runScript(this, "cp_containers.sh", new String[]{"create", n});
                refreshContainers();
            })
            .setNegativeButton("Отмена", null)
            .show();
    }
    void deleteContainerDialog() {
        String act = activeContainer();
        if (act.isEmpty()) {
            Toast.makeText(this, "Активен общий контейнер — его удалять нельзя", Toast.LENGTH_SHORT).show();
            return;
        }
        new AlertDialog.Builder(this)
            .setTitle("Удалить контейнер")
            .setMessage("Удалить контейнер " + act + " со всеми файлами? Отменить нельзя.")
            .setPositiveButton("Удалить", (d, w) -> {
                runScript(this, "cp_containers.sh", new String[]{"delete", act});
                List<String> l = containerList();
                l.remove(act);
                saveContainers(l);
                prefs.edit().putString("active", "").apply();
                writeWineConf(this, false);
                refreshContainers();
                refreshStatus();
            })
            .setNegativeButton("Отмена", null)
            .show();
    }
    void pickExe() {
        if (!hasStorage()) {
            askStorage();
            return;
        }
        List<String> found = new ArrayList<>();
        File sd = Environment.getExternalStorageDirectory();
        scan(new File(sd, "Download"), 0, found);
        scan(new File(sd, "Games"), 0, found);
        scan(new File(homeOf(this), "Download"), 0, found);
        if (found.isEmpty()) {
            Toast.makeText(this, "exe не найден в /sdcard/Download и /sdcard/Games. Скопируй установщик или папку игры туда и попробуй снова", Toast.LENGTH_LONG).show();
            return;
        }
        new AlertDialog.Builder(this)
            .setTitle("Выбери exe для контейнера")
            .setItems(found.toArray(new String[0]), (d, w) -> {
                prefs.edit().putString("exe_" + activeContainer(), found.get(w)).apply();
                refreshGamePath();
            })
            .show();
    }
    void scan(File dir, int depth, List<String> out) {
        if (dir == null || depth > 4 || out.size() > 400) return;
        File[] fs = dir.listFiles();
        if (fs == null) return;
        for (File f : fs) {
            if (f.isDirectory()) scan(f, depth + 1, out);
            else if (f.getName().toLowerCase().endsWith(".exe")) out.add(f.getAbsolutePath());
        }
    }
    boolean hasStorage() {
        if (Build.VERSION.SDK_INT >= 30) return Environment.isExternalStorageManager();
        return ContextCompat.checkSelfPermission(this, Manifest.permission.READ_EXTERNAL_STORAGE) == PackageManager.PERMISSION_GRANTED;
    }
    void askStorage() {
        if (Build.VERSION.SDK_INT >= 30) {
            try {
                startActivity(new Intent(android.provider.Settings.ACTION_MANAGE_APP_ALL_FILES_ACCESS_PERMISSION, Uri.parse("package:" + getPackageName())));
            } catch (Exception e) {
                try {
                    startActivity(new Intent(android.provider.Settings.ACTION_MANAGE_ALL_FILES_ACCESS_PERMISSION));
                } catch (Exception e2) {}
            }
        } else {
            ActivityCompat.requestPermissions(this, new String[]{Manifest.permission.READ_EXTERNAL_STORAGE}, 201);
        }
        Toast.makeText(this, "Разреши доступ ко всем файлам — иначе exe не найти", Toast.LENGTH_LONG).show();
    }
    void startMoboxMenu() {
        File m = new File(prefixOf(this) + "/bin/mobox");
        if (!m.exists()) {
            Toast.makeText(this, "Сначала установи Mobox", Toast.LENGTH_SHORT).show();
            return;
        }
        Intent i2 = new Intent();
        i2.setClassName(getPackageName(), "com.termux.app.RunCommandService");
        i2.setAction("com.termux.RUN_COMMAND");
        i2.putExtra("com.termux.RUN_COMMAND_PATH", m.getAbsolutePath());
        i2.putExtra("com.termux.RUN_COMMAND_ARGUMENTS", new String[]{});
        i2.putExtra("com.termux.RUN_COMMAND_WORKDIR", homeOf(this));
        i2.putExtra("com.termux.RUN_COMMAND_BACKGROUND", false);
        try {
            startService(i2);
        } catch (Exception e) {
            Toast.makeText(this, "Не удалось открыть меню: " + e.getMessage(), Toast.LENGTH_LONG).show();
        }
    }
    void play() {
        if (!new File(prefixOf(this) + "/glibc/opt/scripts/mobox_menu").exists()) {
            Toast.makeText(this, "Сначала установи Mobox", Toast.LENGTH_SHORT).show();
            return;
        }
        String exe = activeExe();
        if (exe.isEmpty()) {
            Toast.makeText(this, "Сначала выбери exe (кнопка ВЫБРАТЬ EXE)", Toast.LENGTH_SHORT).show();
            return;
        }
        runScript(this, "cp_launch.sh", new String[]{exe});
    }
}
''')
f.close()
print('part2 ok')
