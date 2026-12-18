"""NOAA solar position (declination and equation of time), our own code."""
import math


def sun(jd):
    """Declination (degrees) and equation of time (minutes) at Julian day `jd` (UT)."""
    T = (jd - 2451545.0) / 36525
    L0 = (280.46646 + T * (36000.76983 + T * 0.0003032)) % 360
    M = 357.52911 + T * (35999.05029 - 0.0001537 * T)
    e = 0.016708634 - T * (0.000042037 + 0.0000001267 * T)
    C = ((1.914602 - T * (0.004817 + 0.000014 * T)) * math.sin(math.radians(M))
         + (0.019993 - 0.000101 * T) * math.sin(math.radians(2 * M))
         + 0.000289 * math.sin(math.radians(3 * M)))
    om = 125.04 - 1934.136 * T
    lam = L0 + C - 0.00569 - 0.00478 * math.sin(math.radians(om))
    eps = 23 + (26 + ((21.448 - T * (46.815 + T * (0.00059 - T * 0.001813)))) / 60) / 60 + 0.00256 * math.cos(math.radians(om))
    dec = math.degrees(math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(lam))))
    y = math.tan(math.radians(eps / 2)) ** 2
    eot = 4 * math.degrees(y * math.sin(2 * math.radians(L0)) - 2 * e * math.sin(math.radians(M))
                           + 4 * e * y * math.sin(math.radians(M)) * math.cos(2 * math.radians(L0))
                           - 0.5 * y * y * math.sin(4 * math.radians(L0))
                           - 1.25 * e * e * math.sin(2 * math.radians(M)))
    return dec, eot


def load_local_inputs(name):
    """Third-party published times live in tools/inputs/*.local.json, which git
    ignores. Without the file, say where the numbers come from and stop."""
    import json, pathlib, sys
    path = pathlib.Path(__file__).with_name('inputs') / name
    if not path.exists():
        sys.exit(f"{path} is missing. It holds published times we may not redistribute; "
                 "see tools/inputs/README.md for the sources and the file's format.")
    return json.loads(path.read_text())
