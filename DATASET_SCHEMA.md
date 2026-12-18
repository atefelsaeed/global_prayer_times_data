# Dataset schema (v1 draft)

Files (JSON, UTF-8):

| File | Holds |
|---|---|
| `methods.json` | Calculation methods defined by their values |
| `high_latitude.json` | Global high-latitude / polar rules, each with its own review state |
| `countries.json` | Per country: profiles, and the evidence for them |
| `references.json` | The sources used: name, licence, terms review. Not their numbers |
| `tolerances.json` | Allowed differences, with their adoption status |
| `engines.json` | What each engine declares it can run (example of the contract) |

Time zones are **not** stored. They come from the IANA database.

## Rules that hold for every file

- **`null` means "not determined". `0` means "determined: none".** A convention
  nobody has checked must never read as "no adjustment".
- Every value that came from somewhere carries `origin`. For method parameters,
  from strongest to weakest: `officially_confirmed` (the authority confirmed it;
  needs `reviewed_against_authority: true`), `stated_by_authority` (the
  authority's own published text, read by us), `quoted_from_authority_letter`,
  `copied_from_authority_paper` (the authority's paper, through a third party's copy),
  `secondary_report` (someone else reports what the authority said),
  `engine_preset`, `inferred_from_published_times`, `not_stated`. A method with
  an inferred, secondary or unstated value can never be marked `reviewed_against_authority`.
  Solving an engine problem never moves a value up this list.
- No derived field is written by hand. `verification.derived` is produced by
  `tools/derive_status.py` and CI rejects a file where it disagrees.
- A change to one country must not change another country's computed times
  unless the change is explained in the changelog (enforced by the regression run).

## methods.json

A method is **described, not implemented**. The file holds its model and its
parameters; the engine runs it. No formula and no code lives in JSON.

```json
{
  "id": "egyptian",
  "version": "1",
  "calculation_model": "angle_based",
  "parameters": { "fajr_angle": 19.5, "isha": { "angle": 17.5 }, "fixed_adjustments": { "dhuhr": 1 } },
  "parameter_source": { "name": "adhan 2.0.0 preset", "reviewed_against_authority": false },
  "compatible_engines": ["adhan", "global_prayer_times"],
  "geographic_scope": null,
  "effective": { "from": null, "until": null }
}
```

This shows the first version of `egyptian`. The current one is v3, in
`examples/methods.json`.

`calculation_model`:

| Value | Meaning | Parameters |
|---|---|---|
| `angle_based` | Fajr and Isha from sun angles | `fajr_angle`, `isha.angle` |
| `interval_based` | Isha a fixed time after Maghrib | `fajr_angle`, `isha.interval_minutes` (+ optional `interval_minutes_in_ramadan`) |
| `seasonal_formula` | Twilight changes by season/latitude | `formula_id` (a name the engine must know), base angles |
| `correction_table` | Times moved onto a published schedule | `reference_id`, which prayers, bounds |
| `hybrid` | More than one of the above | `components[]`, each with a `role` (`base`, `correction`) and its own model |

- `version` changes whenever a parameter does. Profiles pin it (`method_version`).
- `parameter_source` says where the numbers came from and whether they were
  checked against the authority (`reviewed_against_authority`).
- `geographic_scope` limits where the method may be used (`null` = anywhere);
  `effective` is when its settings are valid.
- `fixed_adjustments` are minutes the method itself adds (absent key = `null`).
- `compatibility_status` is `assumed_not_tested` until an engine has been
  tested, then `tested` (every time agrees) or `cannot_run_exactly` (a value is
  `null`, or a time differs), with `compatibility_report` pointing to the report.
  Each engine in `engines.json` carries its own `compatibility.status`.
- A `correction_table` / `reference_id` may point to a **reference
  implementation** (code that reproduces a published schedule), not to the table.
  The record must say so in `parameter_source.note`.


### Period definitions (e.g. Ramadan)

A rule that applies "in Ramadan" never stores a bare `is_ramadan`. The method
names how the period is decided:

```json
"period_definitions": { "ramadan": { "basis": "unresolved", "source": null, "implementation_note": "…" } }
```

`basis`: `umm_al_qura_calendar` · `hijri_calendar` (a stated conversion) ·
`official_observation` · `explicit_date_range` (with `ranges`) · `unresolved`.
A resolved basis needs a `source`. **Until the source of the rule is
identified the basis stays `unresolved`**, and the profile cannot claim a match with
a published schedule (the `official` and `local` axes read `blocked`).
`implementation_note` records what a given app does today; it is not the source.

### Scope of a correction

```json
"geographic_scope": { "kind": "box", "lat": [16, 33], "lng": [34.5, 56],
  "status": "unverified", "documented_by": null, "edge_margin_degrees": 0.5 }
```

An engine answers, for a place, one of:

| Answer | When |
|---|---|
| `corrected` | scope `documented` and the place is inside |
| `base_method_only` | scope `documented` and the place is outside |
| `unsupported_or_unverified` | scope `unverified`, or the place is within `edge_margin_degrees` of the edge |

A whole method can also be limited by latitude (`kind: latitude_band`,
`abs_lat: [lo, hi]`); the answer is then `applies` or `outside_scope`. Outside it
the result is not the method, and must not be presented as it.

`documented` requires `documented_by.type` of `method_source` or
`independent_test`. **A scope is never widened because a nearby city matched.**
When the answer is not `corrected`, the app must tell the user the result uses
the base method only, and must not present it as the full method.

### Per-prayer sources

A `correction` component lists, for each of the six times, whether it comes from
the correction or from the base engine; one entry can depend on the madhab:

```json
"prayer_sources": { "fajr": "correction", "asr": { "shafi": "correction", "hanafi": "base" }, "isha": "correction" }
```

A result is described as the full method only if **every** time comes from the
correction. Reports show the source of each prayer, not one line for the method.

### Engine contract

`examples/engines.json` is what an engine declares: models, formula ids and
correction references it can run. An engine **must reject** (with the reason)
any method that is not in `compatible_engines`, whose model it does not run,
whose `formula_id` / `reference_id` it does not know, whose fixed minutes are
`null` (undetermined), or whose profile has no method. It must never return an approximation and call it correct.

## high_latitude.json

Global rules, not per-country. Each rule has `applies_from_latitude`, `method`
(`angle_based`, `seventh_of_night`, `reference_latitude`), `reference_latitude`
when needed, `source`, and `review`:

```json
{ "state": "pending_religious_review", "reviewed_by": null, "reviewed_on": null }
```

A country profile can point at a rule or override it, with a reason.

## countries.json

```json
{
  "code": "TR",
  "default_profile": "diyanet",
  "profiles": {
    "diyanet": {
      "method": "turkey",
      "method_version": "1",
      "asr": "standard",
      "extra_adjustments": null,
      "geographic_scope": null,
      "effective": { "from": null, "until": null },
      "high_latitude": { "rule": "global_default" },
      "notes": "…"
    }
  },
  "regions": [],
  "known_disagreements": [],
  "evidence": []
}
```

- **Several profiles per country** are allowed (UK: more than one convention is
  in everyday use). `default_profile` is what an app uses when the user chose nothing.
- `method` may be `null` with `provisional_method` set. That says "the method
  is not established; this is what an app may use meanwhile".
- Method vs `extra_adjustments`: minutes that belong to the *method's authority*
  go in the method; minutes that only apply in this country/profile go in
  `extra_adjustments` and add to the method's.
- `regions` (ISO 3166-2) can override a profile. Optional; empty if unneeded.
- `known_disagreements`: `{ "description", "opened", "severity" }`. Never empty
  text; if there is none, the list is empty.

### Evidence record

Only evidence that can raise a state is stored here (`astronomical`, `official`,
`local_mosque`), as a **summary** with a pointer to its report. Daily differences,
statistics and every `secondary_comparison` live in `verification/reports/`,
never in the dataset. `source.reference_id` must exist in `references.json`.
Four rules, enforced by the tool:

1. **Fixtures never enter the dataset.** Invented records live in
   `examples/hypothetical_evidence.json` and are refused anywhere else (`fixture: true`).
2. **Every record has** a source, a licence, `retrieved_on`, a period and `reviewed_on`.
3. **A record belongs to one profile, one place and one period.** Never "a country".
4. **A record does not keep a state for ever** (`valid_until`; a different engine
   version also expires astronomical evidence).

```json
{
  "id": "eg-2026-12-cairo-official",
  "type": "official",
  "profile": "egypt",
  "location": { "name": "Cairo", "lat": 30.04, "lng": 31.23 },
  "period": { "from": "2026-12-01", "to": "2026-12-31" },
  "source": { "reference_id": "…", "name": "…", "license": "…", "retrieved_on": "…" },
  "prayers_covered": ["fajr", "sunrise", "dhuhr", "asr", "maghrib", "isha"],
  "engine": { "name": "adhan", "version": "2.0.0+1" },
  "result": "pass",
  "max_difference_minutes": { "fajr": 1, "sunrise": 0, "dhuhr": 0, "asr": 1, "maghrib": 0, "isha": 1 },
  "tolerance_minutes": { "fajr": 2, "sunrise": 1, "dhuhr": 1, "asr": 1, "maghrib": 1, "isha": 2 },
  "reviewed_by": "…",
  "reviewed_on": "2026-12-20",
  "valid_until": "2027-12-31",
  "report": "verification/reports/…"
}
```

- `type`: `astronomical`, `official`, `local_mosque`, `secondary_comparison`,
  `regression_baseline` (see `VERIFICATION_LEVELS.md` for what each can prove).
- Differences are **per prayer**. A single number hides Fajr/Isha drift.
- `redistributable: false` means the numbers stay out of the repository; only
  the report (differences, not the source's times) is kept.
- `valid_until` is required for `official` and `local_mosque`.
