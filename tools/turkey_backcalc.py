"""Back-calculation of Diyanet's published Ankara times (our own analysis, 2026-12-18).

Reads the published times from tools/inputs/turkey_published_times.local.json,
which is not in git (third-party data, all rights reserved by Diyanet; see
tools/inputs/README.md). Coordinates: Diyanet's own for Ankara
(vakithesaplama.diyanet.gov.tr/vakit_kiyaslamalari.php). Temkin removed as
Diyanet states it (temkin.php): Güneş +7, Öğle -5, İkindi -4, Akşam -7.
Run: python3 -E tools/turkey_backcalc.py
"""
import math, datetime as dt
from noaa_sun import load_local_inputs, sun
LAT, LNG, TZ = 39.938, 32.848, 3
rows = [(tuple(r['date']), r['imsak'], r['gunes'], r['ogle'], r['ikindi'], r['aksam'], r['yatsi'])
        for r in load_local_inputs('turkey_published_times.local.json')['rows']]
def utc(d, hhmm, shift=0):
    h, m = map(int, hhmm.split(':'))
    return dt.datetime(*d, h, m, tzinfo=dt.timezone.utc) - dt.timedelta(hours=TZ) + dt.timedelta(minutes=shift)
def alt(t):
    dec, eot = sun(t.timestamp() / 86400 + 2440587.5)
    ha = ((t.hour * 60 + t.minute + t.second / 60 + eot + 4 * LNG) % 1440) / 4 - 180
    r = math.radians
    return (math.degrees(math.asin(math.sin(r(LAT)) * math.sin(r(dec)) + math.cos(r(LAT)) * math.cos(r(dec)) * math.cos(r(ha)))), dec, eot)
print(f"{'date':12}{'fajr':>8}{'isha':>8}{'sunrise':>9}{'sunset':>8}{'dhuhr-transit':>15}{'asr':>8}{'shafi':>7}{'hanafi':>8}")
for d, im, gu, og, ik, ak, ya in rows:
    _, _, eot = alt(utc(d, '12:00'))
    transit = dt.datetime(*d, tzinfo=dt.timezone.utc) + dt.timedelta(minutes=720 - 4 * LNG - eot)
    dec = alt(transit)[1]
    shadow = lambda f: math.degrees(math.atan(1 / (f + math.tan(math.radians(abs(LAT - dec))))))
    print(f"{'%d-%02d-%02d' % d:12}{-alt(utc(d, im))[0]:8.2f}{-alt(utc(d, ya))[0]:8.2f}"
          f"{alt(utc(d, gu, 7))[0]:9.2f}{alt(utc(d, ak, -7))[0]:8.2f}"
          f"{(utc(d, og) - transit).total_seconds() / 60:15.1f}{alt(utc(d, ik, -4))[0]:8.2f}{shadow(1):7.2f}{shadow(2):8.2f}")
