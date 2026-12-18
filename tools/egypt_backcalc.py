"""Back-calculation of Egypt's published times (our own analysis).

Reads the published times from tools/inputs/egypt_published_times.local.json,
which is not in git (third-party data; see tools/inputs/README.md). Prints the
sun's depression at the published Fajr and Isha, the sunrise altitude, Dhuhr
against solar transit, and the Asr altitude against the Shafi'i and Hanafi rules.
Cairo 30.0444 N, 31.2357 E, UTC+2. Run: python3 -E tools/egypt_backcalc.py
"""
import datetime as dt
import math

from noaa_sun import load_local_inputs, sun

LAT, LNG, TZ = 30.0444, 31.2357, 2


def instant(d, hhmm):
    """The UTC instant of a local Cairo clock time (independent of this computer's zone)."""
    h, m = map(int, hhmm.split(':'))
    return dt.datetime(*d, h, m, tzinfo=dt.timezone.utc) - dt.timedelta(hours=TZ)


def alt(d, hhmm):
    t = instant(d, hhmm)
    dec, eot = sun(t.timestamp() / 86400 + 2440587.5)
    ha = ((t.hour * 60 + t.minute + eot + 4 * LNG) % 1440) / 4 - 180
    r = math.radians
    a = math.degrees(math.asin(math.sin(r(LAT)) * math.sin(r(dec)) + math.cos(r(LAT)) * math.cos(r(dec)) * math.cos(r(ha))))
    return a, 720 - 4 * LNG - eot + TZ * 60


def shift(hhmm, minutes):
    h, m = map(int, hhmm.split(':'))
    total = h * 60 + m + minutes
    return f"{total // 60:02d}:{total % 60:02d}"


def asr_alt(d, factor):
    t = dt.datetime(*d, 10, 0, tzinfo=dt.timezone.utc) - dt.timedelta(hours=TZ)
    dec, _ = sun(t.timestamp() / 86400 + 2440587.5)
    return math.degrees(math.atan(1 / (factor + math.tan(math.radians(abs(LAT - dec))))))


data = load_local_inputs('egypt_published_times.local.json')
for c in data['pass1']:
    d = tuple(c['date'])
    af, noon = alt(d, c['fajr']); ai, _ = alt(d, c['isha'])
    af1, _ = alt(d, shift(c['fajr'], -1)); ai1, _ = alt(d, shift(c['isha'], 1))
    out = f"{c['source']} {d}: fajr depression {-af:.2f} (at -1min {-af1:.2f}); isha {-ai:.2f} (at +1min {-ai1:.2f})"
    if c['sunrise']:
        out += f"; sunrise alt {alt(d, c['sunrise'])[0]:.2f}; dhuhr pub {c['dhuhr']} vs transit {int(noon // 60)}:{noon % 60:04.1f}"
    print(out)

print("--- Asr check (published Asr altitude vs Shafi'i / Hanafi) ---")
for c in data['pass2']:
    d = tuple(c['date'])
    af, noon = alt(d, c['fajr']); ai, _ = alt(d, c['isha']); aa, _ = alt(d, c['asr'])
    print(f"{c['source']} {d}: fajr {-af:.2f} isha {-ai:.2f} sunrise {alt(d, c['sunrise'])[0]:.2f} "
          f"transit {int(noon // 60)}:{noon % 60:04.1f} pub {c['dhuhr']} | asr alt {aa:.2f} "
          f"shafi {asr_alt(d, 1):.2f} hanafi {asr_alt(d, 2):.2f}")
