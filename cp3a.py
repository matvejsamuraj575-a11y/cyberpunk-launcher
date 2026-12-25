import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/res/layout/activity_cp_launcher.xml')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#0b0f14" android:fillViewport="true">
<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical" android:padding="24dp" android:gravity="center_horizontal">
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="CYBERPUNK 2077" android:textColor="#f9ec10" android:textSize="30sp" android:letterSpacing="0.1"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="CP LAUNCHER - MOBOX EDITION" android:textColor="#3ea8ff" android:textSize="12sp" android:letterSpacing="0.05"/>
<TextView android:id="@+id/CpStatus" android:layout_width="wrap_content" android:layout_height="wrap_content" android:textColor="#cfd8dc" android:textSize="13sp" android:layout_marginTop="16dp" android:gravity="center"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="КОНТЕЙНЕР ИГРЫ" android:textColor="#f9ec10" android:textSize="11sp" android:layout_marginTop="20dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/CpSpinnerContainer" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="6dp"/>
<Button android:id="@+id/CpBtnNewContainer" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="8dp" android:text="СОЗДАТЬ КОНТЕЙНЕР" android:textSize="12sp"/>
<Button android:id="@+id/CpBtnDelContainer" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="6dp" android:text="УДАЛИТЬ КОНТЕЙНЕР" android:textSize="12sp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ИГРА (EXE)" android:textColor="#f9ec10" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<TextView android:id="@+id/CpGamePath" android:layout_width="match_parent" android:layout_height="wrap_content" android:textColor="#90a4ae" android:textSize="12sp" android:gravity="center" android:layout_marginTop="4dp"/>
<Button android:id="@+id/CpBtnPickExe" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="6dp" android:text="ВЫБРАТЬ EXE" android:textSize="12sp"/>
<Button android:id="@+id/CpBtnSettings" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="12dp" android:text="ПОЛНЫЕ НАСТРОЙКИ" android:textSize="12sp"/>
<Button android:id="@+id/CpBtnMobox" android:layout_width="match_parent" android:layout_height="52dp" android:layout_marginTop="16dp" android:text="УСТАНОВИТЬ MOBOX" android:textSize="12sp"/>
<Button android:id="@+id/CpBtnStart" android:layout_width="match_parent" android:layout_height="52dp" android:layout_marginTop="8dp" android:text="ЗАПУСТИТЬ MOBOX (WINE)" android:textSize="12sp"/>
<Button android:id="@+id/CpBtnPlay" android:layout_width="match_parent" android:layout_height="58dp" android:layout_marginTop="8dp" android:text="ИГРАТЬ" android:textSize="14sp"/>
<Button android:id="@+id/CpBtnTerm" android:layout_width="match_parent" android:layout_height="44dp" android:layout_marginTop="8dp" android:text="ТЕРМИНАЛ" android:textSize="12sp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Совет: в приложении Termux:X11 выстави Display resolution mode = exact и то же разрешение, что в пресете графики. Иначе картинка не совпадёт." android:textColor="#607d8b" android:textSize="11sp" android:layout_marginTop="16dp" android:gravity="center"/>
</LinearLayout>
</ScrollView>
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
