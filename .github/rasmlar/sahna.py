import time
from telefon import *

PKG = begin('uz.mros.launcher', 'ilova.apk')
sh('cmd', 'package', 'set-home-activity', 'uz.mros.launcher/.MainActivity')
sh('input', 'keyevent', 'HOME')
time.sleep(8)
tap('Boshlash', wait=8, hold=110)
for _ in range(4):
    if not tap('Keyinroq', 'Tayyor', 'Davom etish', 'Boshlash', tries=2, wait=6, hold=110):
        break
sh('input', 'keyevent', 'HOME')
time.sleep(4)
shot('01-bosh-ekran')
swipe(0.5, 0.45, 0.5, 0.75, 200)
time.sleep(2)
shot('02-qidiruv')
back()
sh('input', 'keyevent', 'HOME')
time.sleep(2)
swipe(0.9, 0.01, 0.9, 0.45, 250)
time.sleep(2)
shot('03-boshqaruv-markazi')
sh('input', 'keyevent', 'HOME')
time.sleep(2)
start('uz.mros.launcher/.SettingsActivity', wait=5)
shot('04-sozlamalar')
tap('Fon rasmi', wait=3)
shot('05-fonlar')
back()
tap('Ikonkalar', wait=3)
shot('06-ikonkalar')
