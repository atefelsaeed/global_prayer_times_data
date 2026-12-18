# Terms of AlAdhan and PrayTimes.org: what we may and may not do

**Phase 1 of the plan Atef approved on 2026-12-18.** Reading only. Nothing in
the dataset (`examples/`), in Miqat or in the package was changed. The
proposals at the end wait for Atef's approval.

Read on **2026-12-18**, in full, in the browser (the page text itself, not a
summary). The licence files were read through GitHub and the npm registry.

This is a reading of what the pages say. It is not legal advice.

---

## Summary

| | AlAdhan (API and website) | PrayTimes.org: code v3 | PrayTimes.org: v2 code and website |
|---|---|---|---|
| Licence | **none** for the outputs | **MIT** | v2: **LGPL v3 + credit with a link**; website and docs: **© 2007–2026, no licence** |
| Use for a private comparison | not forbidden, and not granted either (A3) | **allowed** | not needed |
| Store its outputs in the dataset or a public repo | **no**, unless they give permission | **yes, for outputs of the code we run ourselves**, keeping the MIT notice with any copy of the code | **no** |
| Publish only the differences in minutes | not settled: no text allows or forbids it, so we wait | allowed | — |
| Copy its text or tables | no | the code yes (MIT); the docs no | no |
| Authority | **none**: it says its times may not match the authorities | **none**: an independent project that belongs to no organisation | none |
| Independent of the other? | **no**: AlAdhan calculates with PrayTimes's methods (A4) | — | — |

---

## AlAdhan

### Sources read

| # | Link | What it holds |
|---|---|---|
| A1 | https://aladhan.com/credits-and-terms | Credits, then "Terms and Conditions", last updated 13 November 2026 |
| A2 | https://islamic.network/terms-and-conditions.html | The terms of every Islamic Network service (AlAdhan is one of them) |
| A3 | https://aladhan.com/prayer-times-api, and its OpenAPI file https://api.aladhan.com/v1/documentation/openapi/prayer-times/yaml | API description |
| A4 | https://aladhan.com/about | History of the service |
| — | https://aladhan.com/terms | **404.** The link we recorded on 2026-12-15 no longer exists. A1 replaces it |

### What the text says

1. **Free, no account.** The website and the API are completely free and need
   no account (A1).
2. **No licence for the outputs.** A1 has no licence, no attribution rule, and
   no rule on storing, caching or redistributing. The OpenAPI file (A3) has no
   `license` field and no `termsOfService`.
3. **No permission for any particular use.** A1 ends its no-warranty clause by
   saying they "do not give express permission or written authorisation for any
   specific use cases". A2 is a no-warranty statement only.
4. **Not an authority.** A1 says the times may not be accurate by some
   standards and should be checked with the local mosque. A3 says the times may
   not match the local mosque or government authority.
5. **Built on PrayTimes.** A1 says the times are calculated with the methods and
   formulas described on PrayTimes.org. A4 says the API is built on PrayTimes
   code.
6. **Privacy.** No log is kept for more than 29 days (A1).
7. **Copyright.** A1 says the audio files and third-party libraries keep their
   own copyrights. It says nothing about the computed times.

### What we conclude, and from which point

| Use | Answer | Based on |
|---|---|---|
| Call the API to compare it, privately, with our engine | Not forbidden, and not explicitly granted. Our reading: acceptable as an unpublished internal check, as Decision 1 already treats it (`secondary_comparison`) | 1, 2, 3 |
| Store AlAdhan's times in the dataset or in a public repo, for example moving Miqat's `world_prayer_times_test` fixtures into the package | **No, unless they give permission.** There is no licence, and they explicitly give no permission. Decision 9 stays | 2, 3 |
| Publish only the differences in minutes | **Not decided.** Nothing allows or forbids it. Until permission or a decision, we publish nothing derived from it | 2, 3 |
| Count it as evidence for any country | **No.** It says itself that it is not the authority | 4 |
| Count it as a second, independent confirmation beside PrayTimes | **No.** It calculates with PrayTimes's methods | 5 |

---

## PrayTimes.org

### Sources read

| # | Link | What it holds |
|---|---|---|
| P1 | https://github.com/zarrabi/praytime (`LICENSE`), and https://www.npmjs.com/package/praytime | Current library 3.2.0: **MIT**, Copyright (c) 2007-2025 Hamid Zarrabi-Zadeh. GitHub labels it "Other" only because the file starts with a header; the text is the standard MIT licence |
| P2 | https://praytimes.org/code/praytime/src/praytime.js | The code's header: v3.2, `License: MIT` |
| P3 | https://praytimes.org/code/v2/js/PrayTimes.js | The old v2.5 (2017): `GNU LGPL v3.0`, plus terms of use requiring credit with a link back to PrayTimes.org and that the copyright block stay |
| P4 | https://praytimes.org/docs/code | Lists the three versions (2025, 2017, 2009) and the public repos |
| P5 | https://praytimes.org/docs/credits | An independent international project that belongs to no organisation |
| P6 | https://praytimes.org/, https://praytimes.org/docs/calculation | Footer `© 2007–2026 PrayTimes.org`; no licence on these pages |

### What we conclude

| Use | Answer | Based on |
|---|---|---|
| Run praytime.js v3 ourselves and use its times in a comparison, even published | **Allowed.** MIT allows use, copying and modification. It has no condition on outputs; the only condition is to keep the notice with any copy of the code | P1, P2 |
| Bundle or copy praytime.js v3 into our repo | Allowed, with its MIT notice | P1 |
| Use the v2 code (PrayTimes.js 2.5) | **Avoid it.** It is LGPL v3 and has extra conditions; v3 under MIT is enough | P3 |
| Copy text or tables from the website or the docs | **No.** All rights reserved, with no licence. We may link to them and state facts such as an angle, with the source named | P6 |
| Store times shown on the praytimes.org website | **No**, same reason as AlAdhan. If we need its times, we generate them from the MIT code | P6 |
| Count it as an authority or as evidence | **No.** It is independent and cites no authority for its method table. It stays a `conceptual_reference` (Decision 15) | P5 |

---

## Effect on the release blockers

The two blockers say "terms of use not reviewed". The terms have now been read
and documented, so both can close as **reviewed**. The outcome of the review is
restrictive:

- **AlAdhan:** a private comparison only. Nothing is stored or published from
  it.
- **PrayTimes:** the website is a conceptual reference only. The v3 code under
  MIT can be used freely.

Closing these two blockers **raises no verification level**. Neither source
has authority (Decision 1 and Decision 15).

## Proposals waiting for Atef's approval

None of these has been done.

1. **Record the review in `examples/references.json`.**
   - For `aladhan_api` and `praytimes_org`: `terms_reviewed_on: 2026-12-18`,
     `license`, and a note pointing to this file.
   - Fix AlAdhan's link: it is no longer `/terms`.
   - Add a separate reference for the praytime.js v3 code (MIT), because its
     terms differ from the website's.
   - Effect: release blockers go from **11 to 9**.
2. **An independent reference for the world-cities test.** Instead of AlAdhan's
   recordings, which may not be moved, generate the expected times with
   praytime.js v3 (MIT) and compare them with the package.
   - Note: this does not replace evidence from an authority. It is one more
     calculator, independent of adhan.
3. **AlAdhan:** if we ever want to publish differences derived from it, we ask
   them for permission first. That needs your approval, as with any message.

## Remaining open

- The Miqat test `world_prayer_times_test` and its fixtures, recorded from
  AlAdhan, stay in Miqat only. Their status does not change.
- The licence of Islamic Network's calculation code (on 1x.ax) was not read. We
  do not use it.
