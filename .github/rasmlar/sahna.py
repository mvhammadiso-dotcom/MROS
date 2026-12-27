import time
from telefon import *

PKG = begin('uz.mros.launcher', 'ilova.apk')
sh('cmd', 'package', 'set-home-activity', 'uz.mros.launcher/.MainActivity')
sh('input', 'keyevent', 'HOME')
time.sleep(8)


def oq(y):
    # animatsiya to'xtamagani uchun matn o'qilmaydi: oq tugma rangidan topiladi
    s = small()
    r = int((y - .06) / .91 * 110)
    return min(s[r * 54 + 18], s[r * 54 + 35]) > 235


for _ in range(25):
    if oq(.888):
        print('Boshlash'); at(.5, .888, 6)
    elif oq(.832):
        print('Keyinroq'); at(.5, .832, 6)
    elif _ > 8:
        break
    else:
        time.sleep(3)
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
