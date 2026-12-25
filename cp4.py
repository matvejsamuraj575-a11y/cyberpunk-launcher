import os, sys
APP = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
p = os.path.join(APP, 'app/src/main/res/raw/cp_containers.sh')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''#!/data/data/com.termux/files/usr/bin/bash
cmd=$1
C=$PREFIX/glibc/opt/containers
CONF=$PREFIX/glibc/opt/conf/wine_path.conf
case "$cmd" in
create)
n=$2
if [ -z "$n" ]; then
echo "Не указано имя контейнера"
exit 1
fi
mkdir -p "$C"
if [ -e "$CONF" ]; then
. "$CONF" 2>/dev/null
else
WINEPREFIX=""
fi
if [ -n "$WINEPREFIX" ] && [ -d "$WINEPREFIX" ]; then
echo "Копирую контейнер из $WINEPREFIX"
echo "Это может занять несколько минут, не закрывай терминал"
cp -a "$WINEPREFIX" "$C/$n" || { echo "Ошибка копирования"; exit 1; }
echo "Готово: контейнер $n создан из текущего"
else
mkdir -p "$C/$n"
echo "Контейнер $n создан пустым. Первый запуск Mobox заполнит его."
fi
;;
delete)
n=$2
if [ -z "$n" ]; then
echo "Не указано имя контейнера"
exit 1
fi
rm -rf "$C/$n"
echo "Контейнер $n удалён"
;;
list)
ls -1 "$C" 2>/dev/null
;;
*)
echo "Использование: cp_containers.sh create|delete|list <имя>"
;;
esac
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
p = os.path.join(APP, 'app/src/main/res/raw/cp_mobox_install.sh')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''#!/data/data/com.termux/files/usr/bin/bash
echo "Скачиваю установщик Mobox"
curl -fsSL https://raw.githubusercontent.com/olegos2/mobox/main/install -o "$HOME/mobox-install" || { echo "Нет интернета или ошибка скачивания"; exit 1; }
echo "Запускаю установку Mobox."
echo "В установщике выбери пункт 2 (mobox wow64), на вопросы отвечай Y и дай доступ к хранилищу."
. "$HOME/mobox-install"
echo ""
echo "Установка завершена. Вернись в CP Launcher и нажми ЗАПУСТИТЬ MOBOX (WINE)."
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
p = os.path.join(APP, 'app/src/main/res/raw/cp_wine_install.sh')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''#!/data/data/com.termux/files/usr/bin/bash
PKG=$1
if [ -z "$PKG" ]; then
PKG=wine-9.3-vanilla-wow64
fi
function wget-git-q {
wget -q --retry-connrefused --tries=0 --header "PRIVATE-TOKEN: $PRIVATE_TOKEN" "https://gitlab.com/api/v4/projects/$PROJECT_ID/repository/files/$1/raw?ref=main" -O $2
return $?
}
mkdir -p $PREFIX/glibc/opt/package-manager
echo PROJECT_ID=54240888 > $PREFIX/glibc/opt/package-manager/token
. $PREFIX/glibc/opt/scripts/configs
load_package-manager || { echo "Нет интернета или не удалось обновить менеджер пакетов"; exit 1; }
sync-package $PKG && echo "Wine установлен: $PKG" || echo "Ошибка установки $PKG"
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
p = os.path.join(APP, 'app/src/main/res/raw/cp_graphics.sh')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''#!/data/data/com.termux/files/usr/bin/bash
mode=$1
CONF=$PREFIX/glibc/opt/conf/wine_path.conf
if [ ! -e "$CONF" ]; then
echo "Mobox не установлен"
exit 1
fi
. "$CONF"
G=$(find "$WINEPREFIX/drive_c" -iname Cyberpunk2077.exe 2>/dev/null | head -1)
if [ -z "$G" ]; then
echo "Cyberpunk2077.exe не найден в контейнере $WINEPREFIX"
echo "Установи игру в этот контейнер (GOG-инсталлятор) и запусти хотя бы раз"
exit 1
fi
GD=$(dirname "$G")
GD=$(dirname "$GD")
GD=$(dirname "$GD")
PC=$GD/engine/config/platform/pc
mkdir -p "$PC"
if [ "$mode" = "off" ]; then
rm -f "$PC/cp_low.ini"
echo "Понижение графики отменено (cp_low.ini удалён)"
exit 0
fi
cat > "$PC/cp_low.ini" <<EOF
[Crowd]
Enabled = false
EnablePedestrians = false
EnableVehicles = false
[Rendering/AsyncCompute]
Enable = false
[WaterSimulation]
UseAsyncComputeFFT = false
[AI]
EnableLowFPSDetection = false
[Developer/FeatureToggles]
ChromaticAberration = false
EOF
echo "Понижение графики применено: $PC/cp_low.ini"
echo "В самой игре выстави пресет Low и отключи Ray Tracing - это дополнительно ускорит игру."
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
p = os.path.join(APP, 'app/src/main/res/raw/cp_launch.sh')
os.makedirs(os.path.dirname(p), exist_ok=True)
f = open(p, 'w', encoding='utf-8')
f.write('''#!/data/data/com.termux/files/usr/bin/bash
EXE=$1
if [ -z "$EXE" ]; then
echo "Не указан exe"
exit 1
fi
CONF=$PREFIX/glibc/opt/conf/wine_path.conf
if [ ! -e "$CONF" ]; then
echo "Mobox не установлен"
exit 1
fi
. $PREFIX/glibc/opt/scripts/configs 2>/dev/null
load_configs
if ! pgrep -f "app_process / com.termux.x11" >/dev/null; then
echo "Сессия Wine не запущена."
echo "Нажми ЗАПУСТИТЬ MOBOX (WINE), выбери Start Wine и дождись рабочего стола."
echo "Затем снова нажми ИГРАТЬ."
exit 1
fi
if [ ! -e "$WINEPREFIX/.update-timestamp" ]; then
echo "Контейнер ещё не инициализирован. Запусти Mobox (Start Wine) один раз."
exit 1
fi
cd "$(dirname "$EXE")" || { echo "Папка не найдена: $EXE"; exit 1; }
echo "Запускаю: $EXE"
DISPLAY=:0 taskset -c $PRIMARY_CORES $GLIBC_BIN/box64 $GLIBC_BIN/wine start /unix "$EXE" >/dev/null 2>&1
sleep 2
echo "Отправлено. Если окно игры не появилось - проверь Termux:X11 и лог /sdcard/mobox_log.txt"
''')
f.close()
print('wrote', p, os.path.getsize(p), 'bytes')
