"""
Physical and unit-conversion constants, derived from their official sources.

The time and length conversion factors come from `scipy.constants` (already a project dependency),
which carries the CODATA-recommended values and the IAU 2012 exact definition
of the astronomical unit (Resolution B2: 1 au = 149 597 870 700 m, exactly).
The solar gravitational parameter below is the fixed JPL value required by
Build Guide v3.1 Task 2. The pilot uses km and days independently.
"""

from math import tau as _tau

from scipy import constants as _sc

# --- Official base values ----------------------------------------------------
ASTRONOMICAL_UNIT_KM = _sc.au / 1000.0             # 149_597_870.7 km — IAU 2012 exact
SECONDS_PER_DAY = _sc.day                          # 86_400.0 s (SI)
DAYS_PER_JULIAN_YEAR = _sc.Julian_year / _sc.day   # 365.25 — IAU Julian year

# --- Derived unit conversions --------------------------------------------------
# 1 km/s expressed in AU/day: (86 400 s/day) / (149 597 870.7 km/AU) ≈ 5.7755e-4
KILOMETERS_PER_SECOND_TO_ASTRONOMICAL_UNITS_PER_DAY = SECONDS_PER_DAY / ASTRONOMICAL_UNIT_KM

# JPL DE440 solar GM in SI. Simulation masses are ratios to the solar mass.
SOLAR_GM_SI = 1.32712440041279419e20
DAYS_PER_CODE_TIME = DAYS_PER_JULIAN_YEAR / _tau
G_CODE = SOLAR_GM_SI * (DAYS_PER_JULIAN_YEAR * SECONDS_PER_DAY / _tau) ** 2 / (
    ASTRONOMICAL_UNIT_KM * 1000
) ** 3
