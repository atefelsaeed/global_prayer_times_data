# Licences

This repository holds three kinds of material under three different sets of
terms. **CC BY 4.0 is applied only to material we wrote and have the right to
license.**

| Material | Licence | Files |
|---|---|---|
| Our code | **MIT** (`LICENSE`) | `tools/**/*.py`, `tools/engine_compat/**` (Dart code, `pubspec.yaml`, `pubspec.lock`), `verification/reports/*.dart` |
| Our dataset and the documents we wrote | **CC BY 4.0**, © 2026 Atef Elsaeed, https://creativecommons.org/licenses/by/4.0/ | `examples/*.json`, every `*.md` file, `.github/**` (issue templates), `verification/reports/*.md` and `*.json` (our own reports and tool outputs) |
| Third-party material | **Not ours to license.** It stays under its owners' terms | See below |

## Third-party material in this repository

| What | Where | Owner and terms | Why it is here |
|---|---|---|---|
| Short quotations of authorities' texts (a sentence or a phrase) | `RESEARCH_*.md` | Their owners: ESA, Dar al-Ifta, Diyanet, the Moonsighting Committee and others. All rights reserved unless stated | Quoted to show the source of a value, with the link and the date read |
| Parameter values published by authorities (angles, minutes, rules) and the Moonsighting Committee's formula coefficients | `examples/methods.json`, `RESEARCH_*.md` | Facts attributed to their sources; each entry names its source in `parameter_source` | A dataset of methods must state their values. We claim no rights over the values themselves, only over our compilation and our notes |
| Names, links and titles of sources | everywhere | Their owners | Citation |

## Third-party material deliberately **not** in this repository

| What | Why | Where it lives instead |
|---|---|---|
| Published prayer times of ESA, Dar al-Ifta, NRIAG and Diyanet, used in our back-calculations | All rights reserved | `tools/inputs/*.local.json`, which git ignores. `tools/inputs/README.md` says how to obtain them |
| Values returned by the AlAdhan API | No licence for its outputs | The report keeps a summary only |
| Times returned by the Moonsighting Committee's API | No terms found | Not stored |
| The input snapshot of the Egypt v3 compatibility run | Its Egypt note quoted published minutes | Withheld. The run repeats from `examples/methods.json` (see the report) |

If you believe something here is not ours to publish, please open an issue.
We will remove it first and discuss it after.
