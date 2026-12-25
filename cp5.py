import os, sys, xml.dom.minidom
SRC = sys.argv[1] if len(sys.argv) > 1 else 'app-src'
APP = os.path.join(SRC, 'app')
assert os.path.isdir(APP), 'not a termux-app clone: ' + APP
NEEDLE = '<category android:name="android.intent.category.LAUNCHER"'
MF = os.path.join(APP, 'src/main/AndroidManifest.xml')
m = open(MF, encoding='utf-8').read()
i = m.find(NEEDLE)
assert i >= 0, 'LAUNCHER category not found in manifest'
j = m.find('/>', i)
assert j > i, 'malformed category tag'
k = m.rfind(chr(10), 0, i)
m = m[:k] + m[j + 2:]
ACTS = chr(10).join([
'    <activity android:name="com.cyberpunk.launcher.CyberpunkLauncherActivity" android:exported="true" android:label="CP Launcher" android:configChanges="orientation|screenSize|smallestScreenSize|density|screenLayout|keyboard|keyboardHidden" android:launchMode="singleTask">',
'        <intent-filter>',
'            <action android:name="android.intent.action.MAIN" />',
'            <category android:name="android.intent.category.LAUNCHER" />',
'        </intent-filter>',
'    </activity>',
'    <activity android:name="com.cyberpunk.launcher.CpSettingsActivity" android:exported="false" android:label="CP Launcher settings" />',
''])
m = m.replace('</application>', ACTS + '</application>', 1)
assert m.count('android.intent.category.LAUNCHER') == 1, 'LAUNCHER category count is not 1'
open(MF, 'w', encoding='utf-8').write(m)
SP = os.path.join(APP, 'src/main/res/values/strings.xml')
s = open(SP, encoding='utf-8').read()
if '<string name="app_name">' not in s:
    s = s.replace('<resources>', '<resources>' + chr(10) + '    <string name="app_name">CP Launcher</string>', 1)
open(SP, 'w', encoding='utf-8').write(s)
BASE = os.path.join(APP, 'src/main')
CHECK = [
    BASE + '/java/com/cyberpunk/launcher/CyberpunkLauncherActivity.java',
    BASE + '/java/com/cyberpunk/launcher/CpSettingsActivity.java',
    BASE + '/res/layout/activity_cp_launcher.xml',
    BASE + '/res/layout/activity_cp_settings.xml',
    BASE + '/res/raw/cp_containers.sh',
    BASE + '/res/raw/cp_mobox_install.sh',
    BASE + '/res/raw/cp_wine_install.sh',
    BASE + '/res/raw/cp_graphics.sh',
    BASE + '/res/raw/cp_launch.sh',
]
for f in CHECK:
    assert os.path.isfile(f) and os.path.getsize(f) > 100, 'missing file: ' + f
for f in CHECK:
    if f.endswith('.xml'):
        xml.dom.minidom.parse(f)
for f in CHECK:
    if f.endswith('.java'):
        t = open(f, encoding='utf-8').read()
        assert t.count('{') == t.count('}'), 'brace mismatch: ' + f
xml.dom.minidom.parse(MF)
print('CP Launcher finalize: OK')
