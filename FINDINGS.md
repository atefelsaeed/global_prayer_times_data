# What trying the schema on EG, MA, TR, GB showed

Run: `python3 tools/derive_status.py` (validates the examples, checks nine
derivation cases). All pass. That proves the **shape** holds together, not that
any country's values are right: every entry is still `candidate`.

## Things the four countries forced into the design

1. **Miqat has no country→method table today.** The user picks a method by
   hand, default Muslim World League. So this dataset is new content to be
   researched, not an export of something we already trust.
2. **Morocco: the method is unknown.** Needed `method: null` plus
   `provisional_method`, and the rule "`null` = not determined, `0` = none".
   Without it an unchecked convention would read as "no adjustment".
3. **Turkey: the minute conventions belong to the method.** Added
   `fixed_adjustments` on methods, and `extra_adjustments` on profiles for
   minutes that only apply in one place.
4. **Moonsighting (UK profile): not expressible as angles.** The engine changes
   Fajr/Isha by season and latitude. Added `custom_algorithm` and
   `complete: false`. Engine independence is therefore partial for such methods.
5. **UK: several conventions in daily use.** Profiles per country, and a
   disagreement marked `by_design`, not an error.
6. **`regions` was needed by none of the four.** Kept optional. If nothing real
   needs it by the time we have ~20 countries, remove it.
7. **High-latitude rules are global, and both are pending religious review.**
   The 48–66° default in Miqat is a product decision that differs from the
   Council's 2007 clarification; the file says so.

## Not tested yet (be careful with any claim about these)

- **Real evidence records.** Only invented ones, to test the derivation.
- **Umm al-Qura (SA).** Miqat applies its own correction table
  (`umm_al_qura_vectors.csv`), so it is not "angle + interval". It will need a
  `custom_algorithm` entry like moonsighting, and is the next country to try.
- **Tolerances** (±1 / ±2 min) are proposals. Nothing has been measured against
  an official table.
- **Morocco's Ramadan clock change.** Time zones come from IANA, but evidence
  for Morocco must span Ramadan or it proves little.
- **The `redistributable: false` path**, where only differences are stored.
- **Licences** of any official table before it is used as evidence.

## Decisions I need from you

1. Is "implementation cross-check never raises a state" right? It makes
   AlAdhan comparisons informational only. I think so, because it may share our
   assumptions.
2. Do we try SA (Umm al-Qura) next, since it is the hardest case?
3. Documents in English (public project) as written here, or Arabic?


---

## Round 2 (after your review) — what changed and what it showed

Changes: `calculation_model`, versioned methods, engine contract, evidence type
renamed to `secondary_comparison`, four evidence rules, per-profile derivation.
`python3 tools/derive_status.py` now checks: the nine earlier cases (unchanged,
all pass), three new cases (engine-version change, other profile, expired
failure), five evidence-record rules, and which engine rejects which profile.

What Umm al-Qura showed:

1. **It fits as `hybrid`**, but its second component is a *reference
   implementation* of a schedule, not a table. The schema now allows that and
   requires a note. Honest limit: the correction code is an unofficial
   reconstruction, so "Saudi evidence" must come from the authority's schedule, not from it.
2. **A method can be limited to a box** (`geographic_scope`). Outside it, Miqat's
   Umm al-Qura is just the base. The engine must not silently use the base
   inside the scope's complement and call it Umm al-Qura. Not yet expressed as a rule.
3. **Ramadan changes a parameter** (Isha 90 → 120 min), which depends on the Hijri
   date, not only on the place. Encoded as `interval_minutes_in_ramadan`; how
   "Ramadan" is decided (calendar, sighting) is **not** in the dataset yet.
4. **Asr depends on the madhab** inside the correction (`asr_madhabs`). A profile's
   `asr` setting therefore affects whether the correction applies.

What the engine check showed: `adhan` alone rejects the Saudi profile (it cannot
run the correction) and `miqat_prayer_engine` rejects Moonsighting (not
declared compatible). That is the contract working, but the compatibility lists
in the examples are my assumption, not measured.

Still open:
- The exact definition of Ramadan for parameters like (3).
- A rule for "inside / outside geographic_scope".
- Whether `secondary_comparison` results should be stored at all in the dataset
  repo, or only in separate reports (licence question).
- Real tolerances. Nothing was measured.

---

## Round 3 — closing points 1 to 4

Added: `period_definitions` (with `unresolved`), scope states, per-prayer sources
(madhab-dependent), `references.json`, `tolerances.json`, `blocked` / `partial`
states, and a **release-blocker list** the tool prints (`--release` makes it fail).

`python3 tools/derive_status.py` now runs 16 derivation cases (the original nine
unchanged, all pass), 7 evidence-record rules, 5 scope cases, and the engine check.

What stands after this round:

- **Ready to receive real data:** the structure holds the cases we know of
  (angle, interval, seasonal, hybrid with a correction, undetermined method,
  several profiles, madhab-dependent sources).
- **Not ready to publish:** `--release` reports 21 blockers, e.g. tolerances not
  adopted, engine compatibility assumed, parameters not reviewed against any
  authority, Umm al-Qura's Ramadan rule and scope undocumented, reference terms not
  reviewed, and no evidence for any country.
- **What the tool proves:** that it behaves as specified on the cases above.
  It does not prove any calculation rule, tolerance or engine compatibility.

A correction I made to myself: in Round 2 I wrote that `miqat_prayer_engine` is a
declared engine. It is only an example name for Miqat's wrapper around `adhan`
(base + Umm al-Qura correction), and its compatibility is assumed.

---

## Round 4 — first-release scope

- Saudi Arabia is `excluded` from the first release; Umm al-Qura is a `known_method`.
- The tool now separates **release blockers** (EG, MA, TR, GB and the methods they
  use: 16) from **research blockers** (Saudi: 5). `--release` fails only on the first group.
- The tool also fails if an excluded country holds evidence or lacks a reason.
- Reading AlAdhan and PrayTimes showed Turkey's definition differs (AlAdhan has no
  fixed minute adjustments, adhan's preset does); a comparison for Turkey must
  account for that before any difference is called an error.
- Nothing is verified: every included country is still `candidate`, because no
  real evidence exists yet.

## Round 5 — engine compatibility measured (2026-12-18)

- **MWL, Turkey and Moonsighting run exactly** on adhan 2.0.0+1 and on
  global_prayer_times 0.1.0. The engines were given only the dataset's values,
  and 19,032 times per method per engine agreed with each engine's own preset,
  in three device time zones. A negative control with three wrong values was
  caught on both engines.
- **Egypt v2 cannot be run exactly** while its Dhuhr minutes are `null`. Its
  angles agree. Fixing this is decision D in `RESEARCH_egypt.md`.
- **Two bugs found in my own earlier work.** The engine table said "ok" for
  Egypt v2 although a value was undetermined, and the engine entry carried over
  from Miqat did not declare Moonsighting although the package runs it. Both
  are fixed in `derive_status.py` and `engines.json`.
- **Release blockers:** 16 → 12. Report:
  `verification/reports/engine_compat_2026-12-18.md`.

## Round 6 — after review of Round 5 (2026-12-18)

- **Decision D closed: Egypt's Dhuhr is +0, recorded as inferred.** This is
  `egyptian` v3, an explicit new version with v2 kept in its history. It runs
  exactly on both engines, and a +1 control is caught on every Dhuhr. Egypt is
  still `candidate`, and its values are still not reviewed by the authority.
- **`cannot_run_exactly` now stops use, not just a report line.** The engine
  contract refuses such a method, and so does a method with `null` minutes.
  The release blocks on it. Seven self-tests in `derive_status.py` prove these
  guards, plus the confidence rules: an inferred value cannot be marked
  reviewed, `officially_confirmed` needs the authority, `tested` needs a report,
  and a profile pinned to an old version is refused.
- **Reports are frozen.** Round 5's report is unchanged. The v3 run has its own
  report, with the exact input, output and tool, and their sha256.
- **Release blockers: 12 → 11.** The engine-compatibility phase is closed. The
  dataset is **not** ready for release. The 11 left need evidence:
  - 4 countries without evidence
  - tolerances not measured
  - 4 methods whose values are not reviewed against their authorities
  - 2 sets of reference terms not read

  None of them may be closed by lowering a standard.

## Round 7 — terms read, cross-check with praytime.js (2026-12-18)

- **Terms:** see `RESEARCH_terms_aladhan_praytimes.md`.
  - AlAdhan gives no licence for its outputs, and the terms say they give no
    permission for any specific use.
  - The PrayTimes.org website is all rights reserved.
  - praytime.js 3.2.0 is MIT.
  - AlAdhan is built on PrayTimes, so the two are **not** independent.
  - The two "terms not reviewed" blockers close as reviewed. They do not close
    as rights granted. Release blockers: **11 → 9**.
- **The package's world-cities check now uses praytime.js 3.2.0**, pinned by
  npm integrity hash. It covers 42 places on 5 dates. Nothing is taken from
  AlAdhan, and the test is labelled a cross-check, not evidence.
  - Of 1,260 times, 1,143 agree exactly, 107 differ by 1 minute and 10 differ
    by more.
  - The 10 larger gaps are all Asr, from about 53° in winter.
- **Found a real difference in adhan (and so in the package and Miqat).**
  - What it does: `SolarTime.afternoon` uses the sun's declination at 0h UTC
    for the Asr shadow, not the value at noon.
  - How it was confirmed: the NOAA formulas with the noon declination agree
    with praytime.js, and with the 0h declination they give the package's own
    times exactly (Reykjavik 14:23Z, Oslo 12:37Z on 2027-01-15).
  - Size: at most 1 minute at most latitudes, and 2 to 5 minutes from about
    53° in winter.
  - Recorded case by case in the test; nothing in the engine was changed.
    Whether to correct it in the package is a decision for later.
- **Independence, documented:**
  - praytime.js and adhan are different implementations of the same textbook
    method, and praytime.js uses a simpler sun position.
  - The NOAA formulas in `tools/egypt_backcalc.py` are a third implementation
    of the same method.
  - None of the three is an authority.

## Round 8 — Turkey recorded (2026-12-18)

- **Turkey's values have not changed.** They are now sourced to the authority
  where it states them:
  - The four minutes come from Diyanet's own page.
  - The angles and the Asr rule are inferred from the published times.
- **A new origin value, `stated_by_authority`.** It marks a value the authority
  publishes. It differs from `officially_confirmed`, which means the authority
  answered us about our record.
- **Nothing raised:**
  - Turkey stays `candidate`.
  - The blocker `method turkey: parameters not reviewed` stays open.
  - Release blockers: still **9**.

## Round 9 — MWL and Moonsighting reviewed (2026-12-18)

- **MWL.** No MWL text was found for any value:
  - Fajr 18° rests on a secondary report.
  - Isha 17° and Dhuhr +1 rest on calculators only.
  - `RESEARCH_mwl_moonsighting.md`, Part 1.
- **Moonsighting.**
  - The Committee itself states:
    - Dhuhr +5 and Maghrib +3.
    - The comparison rule with 18°.
    - The seventh of the night from 55° to 60°.
  - adhan's seasonal coefficients match a copy of the Committee's paper exactly.
  - Not covered:
    - The rule above 60°.
    - The red and white Shafaq options.
- **The GB profile claimed more than it computes.** Standard Asr with general
  Shafaq is none of the Committee's four options. It was renamed
  `moonsighting_general_shafaq` (Decision 29), and the mismatch is recorded as a
  known disagreement.
- **Release blockers: still 9.**

## Round 10 — prepared for a public draft (2026-12-18)

- **The Egypt back-calculation depended on the computer's time zone.** It turned
  a naive local time into an instant, and had run on a machine set to Cairo
  time. Fixed with explicit UTC.
  - Effect: the corrected angles differ by at most 0.02°, and no conclusion
    changed.
  - The Turkey script never had the problem.
- **Third-party times removed from everything public** (Decision 30). A scan of
  every public-bound file finds no clock time except the package's own computed
  ones.
- **Release blockers: still 9.** No value and no state changed.

---

## Round 11 — sources for MWL, Moonsighting and the Turkey disagreement (Decisions 31–33)

- No value changed in any method (checked against the previous `methods.json`); every version stays.
- MWL: the weakest-sourced method in the dataset. No value has the authority's text;
  Fajr rests on a secondary report, the rest on calculators.
- Moonsighting: most values now come from the Committee's own page. Two gaps
  remain: the coefficients only through a third-party copy, and the rule above 60°.
  The GB profile covers the whole UK, and places above 60° (Shetland) fall outside
  the documented scope.
- Turkey: the 1983 disagreement is recorded; it is not an authority's position.
- Release blockers stay at 9; research blockers at 5. New tool cases: latitude band
  scope (3 points); a secondary-sourced method cannot be marked reviewed.

