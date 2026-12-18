# PUBLIC DRAFT — NOT OFFICIALLY VERIFIED

## Global Prayer Times Dataset

This repository is a public research draft.

- All country and method entries remain candidates.
- No method has been officially confirmed by its responsible authority.
- Inferred values are explicitly identified.
- Nine release blockers remain open.
- Compatibility tests do not establish official accuracy.
- Contributions and independent reviews are welcome.

---

## What this is

The dataset records, for each country:

- which calculation method applies;
- its Asr convention, its minute conventions and its high-latitude rule;
- **where each value came from**, and how sure we are of it.

Methods are defined by their values (angles, intervals, fixed minutes), so any
engine can use them. The dataset does not depend on any one library.

A companion Dart package, [`global_prayer_times`](https://pub.dev/packages/global_prayer_times),
is the engine. It does not read this dataset yet.

### Where the data stands (2026-12-18)

| Country | Method | What is sourced | Status |
|---|---|---|---|
| Egypt | `egyptian` v3 | Fajr 19.5° and Isha 17.5°, quoted from the authority's letter in a Dar al-Ifta fatwa. Dhuhr and Asr inferred from published times | candidate |
| Turkey | `turkey` v1 | The four temkin minutes, stated by Diyanet. Angles and Asr inferred from published times | candidate |
| United Kingdom | `muslim_world_league`, `moon_sighting_committee` | No authority; more than one convention is in use | candidate |
| Morocco | undetermined | Not researched yet | candidate |
| Saudi Arabia | `umm_al_qura` | Research only; excluded from the first release | candidate |

Run `python3 tools/derive_status.py --release` to see the nine open release
blockers.

## How to read it

| File | What it is |
|---|---|
| `DECISIONS.md` | Every decision, numbered and dated |
| `DATASET_SCHEMA.md` | The format, including where a value comes from (`origin`) |
| `VERIFICATION_LEVELS.md` | What `candidate` and the other states mean, and what can raise them |
| `FINDINGS.md` | What each round of work showed |
| `RESEARCH_*.md` | One per country or source: what was read, when, and what follows |
| `examples/*.json` | The data |
| `verification/reports/` | Dated reports. They are kept as written, and later runs get new reports |

## Tools

| Tool | What it does |
|---|---|
| `python3 tools/derive_status.py` | Validates the data, derives every status, runs the self-tests, and lists release blockers |
| `cd tools/engine_compat && dart run bin/check.dart ../../examples/methods.json` | Checks that engines run each method's values exactly |
| `tools/egypt_backcalc.py`, `tools/turkey_backcalc.py` | Our back-calculations of published times. They need local input files we may not redistribute (`tools/inputs/README.md`) |

## Licences

See `LICENSES.md`:

- **Our code** in `tools/` is MIT.
- **The dataset and the documents we wrote** are CC BY 4.0.
- **Third-party material** is under its owners' terms, not ours. Most of it is
  not in this repository at all.

## Contributing

See `CONTRIBUTING.md`. Every proposed value needs a source. No contribution
becomes a confirmed value on its own.
