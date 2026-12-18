# Contributing

Thank you for helping. This dataset is only as good as the sources behind each
value, so contributions are about sources first.

## Proposing a change to a value

Open an issue or a pull request that gives:

1. **What changes:** country, profile, method and parameter, with the current
   value and the proposed value.
2. **The source:**
   - who publishes it, with a link and the date you read it;
   - the exact place in it (a page, a section, or the article of a decision).
3. **What kind of source it is.** It sets the value's `origin` in
   `DATASET_SCHEMA.md`:
   - the responsible authority's own published text (`stated_by_authority`);
   - an authority's answer to a question about our record
     (`officially_confirmed`), with its date and who answered;
   - a quotation of the authority in another official text
     (`quoted_from_authority_letter`);
   - published times you analysed (`inferred_from_published_times`), with your
     method. Publish the derived values, not the times themselves.
4. **The terms of the source**, if you know them: can its values be stored or
   redistributed?

## What happens to a contribution

- **Nothing becomes confirmed automatically.** A merged contribution can:
  - add a source;
  - correct a value;
  - change a value's `origin`.

  It cannot, by itself, raise a country above `candidate`, or mark a method as
  `reviewed_against_authority`.
- **States are derived**, never written by hand. `tools/derive_status.py`
  computes them from the evidence and the rules in `VERIFICATION_LEVELS.md`.
- **A value inferred from published times stays inferred** until the authority
  states or confirms it. The tool refuses to mark such a value as reviewed.
- **A change to a method's values makes a new version** of the method. The old
  version stays in `previous_versions`, with its reason.
- **Engines agreeing is not evidence.** A calculator that produces the same
  times (AlAdhan, PrayTimes, our own package) confirms nothing about what a
  country officially uses.

## What we cannot accept

- **Tables, times or text copied from a source whose terms do not allow it.**
  Most official timetables are "all rights reserved". Link to them and publish
  only what you derived.
- **Personal data**, or anything sent to us in confidence.
- **Values without a source**, however likely they are to be right.

## Before a pull request

```sh
python3 tools/derive_status.py            # must end without PROBLEM lines
python3 tools/derive_status.py --release  # lists the blockers; it is expected to fail while the draft has blockers
cd tools/engine_compat && dart run bin/check.dart ../../examples/methods.json
```

Contributions are accepted under the repository's licences (`LICENSES.md`): MIT
for code in `tools/`, and CC BY 4.0 for data and documents.
