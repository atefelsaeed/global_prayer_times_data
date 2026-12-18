# Engine compatibility, 2026-12-18

Run: `cd tools/engine_compat && dart run bin/check.dart ../../examples/methods.json`.
The raw output is in `engine_compat_2026-12-18.json`.

## What was tested

For each method, the tool builds the engine parameters **only from the
dataset's values** (angles, fixed minutes, formula id). It then compares every
time with the engine's own preset for that method.

- **Engines:** `adhan` 2.0.0+1 called directly, and `global_prayer_times` 0.1.0
  from pub.dev through `prayerTimesFor`.
- **Places:** 13, from 43.5°S to 56°N: Quito, Jakarta, Johannesburg, Buenos
  Aires, Christchurch, Makkah, Cairo, Casablanca, Istanbul, Chicago, Paris,
  London and Edinburgh.
- **Days:** every third day of 2027.
- **Madhabs:** both.

That gives 3,172 cases, or 19,032 times, per method and engine, compared to the
minute in UTC. The run was repeated with the computer set to Africa/Cairo,
America/Los_Angeles and Pacific/Auckland, and the output was identical
byte for byte.

The test also checks that `prayerParameters(method: …)` in the package returns
the preset's angles and minutes.

## Results

| Method | Dataset version | adhan 2.0.0+1 | global_prayer_times 0.1.0 | Status recorded |
|---|---|---|---|---|
| muslim_world_league | 1 | exact | exact | `tested` |
| turkey | 1 | exact | exact | `tested` |
| moon_sighting_committee | 1 | exact | exact | `tested` |
| egyptian | 2 | dhuhr undetermined; every other time agrees | same | `cannot_run_exactly` |
| umm_al_qura | 1 | not tested: no preset to compare with | not tested | `assumed_not_tested` |

## Egypt v2

Egypt v2 has `fixed_adjustments.dhuhr: null`: nobody has determined it
(Decision 22). An engine cannot run a value that is unknown, so the method is
recorded as `cannot_run_exactly`, and the engine contract now refuses it.

With Dhuhr taken from the adhan preset (+1), every time agrees on both
engines. So the angles 19.5° and 17.5° match exactly, and Dhuhr is the only
open point. Closing it is decision D in `RESEARCH_egypt.md`.

## Negative control

A copy of `methods.json` was given three wrong values:

- MWL Fajr set to 18.1°
- Turkey Asr set to +3
- Moonsighting Maghrib set to 0

The tool caught all three on both engines:

| Method | Wrong value | Times that differed |
|---|---|---|
| MWL | Fajr 18.1° | 1,774 Fajr times |
| Turkey | Asr +3 | all 3,172 Asr times |
| Moonsighting | Maghrib 0 | all 3,172 Maghrib times |

## What this does not show

- That any method's values are right for any country. That needs evidence;
  see `reviewed_against_authority` and Decision 21.
- That these places and days cover the high-latitude rules. All the places are
  under 56°, and both runs used the library's default rule. High latitude is
  covered by the package's own tests.
- Umm al-Qura. It has no preset to compare with, and it is excluded from the
  first release.
