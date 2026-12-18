# Verification levels (draft)

There is no single `verified: true`. Each entry has **three independent axes**,
derived from its evidence.

| Axis | Question it answers | Evidence type that can raise it |
|---|---|---|
| `calculation` | Is the maths right for these parameters? | `astronomical` |
| `official` | Does it match the competent authority's published schedule? | `official` |
| `local` | Does it match a trusted local schedule, for the places tested? | `local_mosque` |

States per axis: `none` · `checked` · `partial` · `needs_review` · `failed` · `blocked`.

- `partial`: some prayers are checked, others are not. The state is worked out
  **per time** (fajr, sunrise, dhuhr, asr, maghrib, isha) and then combined; one failed
  time fails the axis.
- `blocked`: evidence exists, but the method has an open question (unresolved
  period definition, undocumented scope), so a claim of match is refused.

Evidence that **cannot** raise any axis:

- `secondary_comparison` (e.g. AlAdhan or any other calculator). Used to find
  differences, never to grant a state: it may share our assumptions. Shown in
  reports only.
- `regression_baseline` (our own earlier output). Proves "nothing changed", not
  "it is right".

## Derivation (the only way a state is produced)

For one axis and **one profile**, look at evidence of its type made for that profile:

1. No record → `none`.
2. Any record with `result: fail` that is not stale → `failed`.
3. A passing record that is stale → `needs_review`. Stale = `valid_until` passed,
   or (astronomical) it was made with another engine version than the one in use.
   A failing record that is stale no longer blocks.
4. Otherwise `checked`, if the passing records meet the **coverage** below.

Coverage:

- `calculation`: at least one location, and all four seasons covered
  (both solstices and both equinoxes, ±7 days), for the engine version tested.
- `official`, `local`: at least one location and one full month. The report
  lists exactly which locations; the state never claims "the country".

A record passes when every per-prayer difference is within its tolerance.

Proposed default tolerances (to be reviewed): sunrise, Dhuhr, Asr, Maghrib ±1 min;
Fajr and Isha ±2 min against published tables (they round and pad), ±1 min
against astronomical references.

Tolerances are `proposed_not_adopted` (`tolerances.json`) until measured against real
references, and that is a release blocker. Engine compatibility is measured per
method (`tools/engine_compat`); a method that is not `tested` on its engines
blocks a release too.

Open disagreements (`known_disagreements`) do not change a state, but a report
prints them next to it.

## What a report says

```
EG   calculation: none   official: none   local: none        (candidate)
TR   calculation: checked official: checked local: none
```

A dataset release states, per entry, which axes are `checked`. Nothing is
described as "approved" because an axis is checked.
