# Engine compatibility, Egypt v3, 2026-12-18

> Redacted 2026-12-18 before publication: one published Dhuhr minute was replaced by a
> description, and the input snapshot is withheld because its Egypt note quoted published
> minutes (see "Files"). Nothing else in this report changed.

This report adds to `engine_compat_2026-12-18.md` (Round 5) and does not
replace it. Round 5 stays as it was: it describes Egypt v2, which could not be
run exactly.

## What changed

Method `egyptian` went from v2 to v3 (Decision 25). v2 stays in the method's
`previous_versions`.

| | v2 | v3 |
|---|---|---|
| Fajr | 19.5° (quoted from the authority's letter) | same |
| Isha | 17.5° (quoted from the authority's letter) | same |
| Dhuhr minutes | `null`, not stated | **0**, `inferred_from_published_times` |
| `reviewed_against_authority` | false | false, unchanged |
| Egypt's status | candidate | candidate, unchanged |

Why 0: on the 5 dates published by NRIAG and ESA/Dar al-Ifta, Dhuhr equals
solar transit rounded to the nearest minute (RESEARCH_egypt.md, C1). The adhan
preset's +1 fits none of them. Rounding up is ruled out too, by a date whose
transit falls 0.2 min past the minute and is published rounded down.

**This is an inference, not a confirmation.** Only the authority can confirm
it; until then the value carries the weaker origin. `derive_status.py` refuses
`reviewed_against_authority: true` on any method with an inferred or unstated
value.

## Run

`cd tools/engine_compat && dart run bin/check.dart ../../examples/methods.json`

- **Cases:** the same 13 places, every third day of 2027, both madhabs, and
  both engines: `adhan` 2.0.0+1 and `global_prayer_times` 0.1.0 from pub.dev.
- **Time zones:** run with the device in Africa/Cairo, America/Los_Angeles and
  Pacific/Auckland; the output was the same byte for byte.
- **The one difference from the preset:** the tool compares Egypt with the
  adhan preset with its Dhuhr minute set to 0. This difference is declared in
  `presetOverrides` with Decision 25 and printed in the output as
  `preset_overrides`. Nothing else may differ.

## Results

| Method | Version | adhan 2.0.0+1 | global_prayer_times 0.1.0 |
|---|---|---|---|
| egyptian | 3 | exact, 19,032 times | exact, 19,032 times |
| muslim_world_league | 1 | exact | exact |
| turkey | 1 | exact | exact |
| moon_sighting_committee | 1 | exact | exact |

**Negative control:** with Egypt's Dhuhr set back to +1 in a copy of the
data, all 3,172 Dhuhr times differed on both engines.

## Files, to repeat the run

| File | What it is | sha256 |
|---|---|---|
| `engine_compat_2026-12-18_input.json` | methods.json as Round 5 read it (Egypt v2) | `34065349…` |
| `engine_compat_2026-12-18.json` | Round 5 output | `049c9577…` |
| `engine_compat_2026-12-18_egypt_v3_input.json` | methods.json for this run (Egypt v3) | `409c112a…`  **withheld from the public repository**: its Egypt note quoted published minutes. Its tool-relevant fields (id, version, model, parameters) equal those of `examples/methods.json`, so the run repeats from that file |
| `engine_compat_2026-12-18_egypt_v3.json` | this run's output | `a5b83c52…` |
| `engine_compat_2026-12-18_egypt_v3_check.dart` | the tool as it ran here | `5d8da892…` |

The Round 5 tool had no `presetOverrides`. This tool gives the same verdicts
for Round 5's input: Egypt v2 still comes out `cannot_run_exactly`.

## What this does not show

The same limits as Round 5 apply:

- It does not show that any value is right for Egypt or any other country.
- It does not cover high latitudes.
- It does not cover Umm al-Qura.
