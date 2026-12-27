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


def ikonkalar():
    # jonli fon o'zgarib turadi, ikonkalar esa joyida: faqat ular solishtiriladi (soat ikonkasisiz)
    s = small()
    return [s[int((y - .06) / .91 * 110) * 54 + int(x * 54)] for y in (.355, .49) for x in (.145, .38, .855)]


bosh = ikonkalar()


def ochildi(name):
    # oyna rostdan ochilgan bo'lsagina saqlanadi (jonli fon ozgina o'zgarib turadi)
    d = sum(abs(x - y) for x, y in zip(bosh, ikonkalar())) / len(bosh)
    print(name, 'farq', round(d, 1))
    if d > 20:
        shot(name)
        return True
    if os.path.exists(f'{OUT}/{name}.png'):
        os.remove(f'{OUT}/{name}.png')
    return False


at(.5, .828, 6)
ochildi('02-qidiruv')
back()
sh('input', 'keyevent', 'HOME')
time.sleep(3)
for y, ms in ((.03, 500), (.012, 700), (.06, 400)):
    swipe(.88, y, .88, .6, ms)
    time.sleep(4)
    if ochildi('03-boshqaruv-markazi'):
        break
sh('input', 'keyevent', 'HOME')
time.sleep(2)
start('uz.mros.launcher/.SettingsActivity', wait=5)
shot('04-sozlamalar')
tap('Fon rasmi', wait=3)
shot('05-fonlar')
back()
tap('Ikonkalar', wait=3)
shot('06-ikonkalar')
