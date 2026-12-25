import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/res/layout/activity_cp_settings.xml')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android" android:layout_width="match_parent" android:layout_height="match_parent" android:background="#0b0f14" android:fillViewport="true">
<LinearLayout android:layout_width="match_parent" android:layout_height="wrap_content" android:orientation="vertical" android:padding="24dp" android:gravity="center_horizontal">
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ПОЛНЫЕ НАСТРОЙКИ" android:textColor="#f9ec10" android:textSize="22sp" android:letterSpacing="0.08"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="WINE" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="18dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerWine" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<Button android:id="@+id/StBtnInstallWine" android:layout_width="match_parent" android:layout_height="44dp" android:layout_marginTop="6dp" android:text="УСТАНОВИТЬ ВЫБРАННОЕ WINE" android:textSize="12sp"/>
<Button android:id="@+id/StBtnWineConf" android:layout_width="match_parent" android:layout_height="44dp" android:layout_marginTop="4dp" android:text="ПЕРЕКЛЮЧИТЬ НА ВЫБРАННОЕ WINE" android:textSize="12sp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="DYNAREC BOX64 (ПРЕСЕТ)" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerDyn" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="DXVK: МАКС. УРОВЕНЬ D3D11" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerFeat" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ОГРАНИЧЕНИЕ FPS" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerFps" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="WSI PRESENT MODE" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerWsi" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<CheckBox android:id="@+id/StChkEsync" android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="WINEESYNC (ускоряет Wine)" android:textColor="#cfd8dc" android:textSize="13sp" android:layout_marginTop="12dp"/>
<CheckBox android:id="@+id/StChkDebug" android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Отладочный режим Mobox (лог)" android:textColor="#cfd8dc" android:textSize="13sp" android:layout_marginTop="6dp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="ПРЕСЕТ ГРАФИКИ (РАЗРЕШЕНИЕ)" android:textColor="#3ea8ff" android:textSize="11sp" android:layout_marginTop="16dp" android:letterSpacing="0.05"/>
<Spinner android:id="@+id/StSpinnerPreset" android:layout_width="match_parent" android:layout_height="wrap_content" android:layout_marginTop="4dp"/>
<Button android:id="@+id/StBtnGraphics" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="10dp" android:text="ПРИМЕНИТЬ DOWNGRADE (КОНФИГИ ИГРЫ)" android:textSize="12sp"/>
<Button android:id="@+id/StBtnGraphicsOff" android:layout_width="match_parent" android:layout_height="44dp" android:layout_marginTop="4dp" android:text="ОТМЕНИТЬ DOWNGRADE" android:textSize="12sp"/>
<Button android:id="@+id/StBtnSave" android:layout_width="match_parent" android:layout_height="52dp" android:layout_marginTop="16dp" android:text="ПРИМЕНИТЬ И СОХРАНИТЬ" android:textSize="13sp"/>
<Button android:id="@+id/StBtnMobox" android:layout_width="match_parent" android:layout_height="46dp" android:layout_marginTop="6dp" android:text="ВСЕ НАСТРОЙКИ MOBOX (МЕНЮ)" android:textSize="12sp"/>
<Button android:id="@+id/StBtnBack" android:layout_width="match_parent" android:layout_height="44dp" android:layout_marginTop="6dp" android:text="НАЗАД" android:textSize="12sp"/>
<TextView android:layout_width="wrap_content" android:layout_height="wrap_content" android:text="Downgrade включает: разрешение пресета (Mobox), отключение толпы и тяжёлых эффектов в конфигах Cyberpunk, лимит FPS и уровень D3D11 в DXVK. Разрешение Termux:X11 выставь вручную тем же значением." android:textColor="#607d8b" android:textSize="11sp" android:layout_marginTop="14dp" android:gravity="center"/>
</LinearLayout>
</ScrollView>
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
