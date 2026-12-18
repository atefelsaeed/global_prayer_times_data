# Muslim World League and Moonsighting Committee: an independent review of each method

**Phase 3 of the plan Atef approved on 2026-12-18.** Research and documentation only. Nothing in the
dataset, in Miqat or in the package was changed. The proposals at the end wait
for Atef's approval.

Both methods were reviewed separately. Engines agreeing on them (Round 5) is
not taken as evidence that their values are right.

Everything was read on **2026-12-18**, in full, in the browser or through the
GitHub API. This is a reading of the sources, not legal advice.

---

## Part 1: Muslim World League (`muslim_world_league` v1)

The dataset records Fajr 18°, Isha 17° and Dhuhr +1 minute, sourced to the
"adhan 2.0.0 preset".

| Value | Primary source found? | What we found |
|---|---|---|
| Fajr 18° | **No MWL text found** | One secondary source (M3) says the MWL Fiqh Council issued "numerous declarations" for the 18° formula. In 2007 the Council formed a committee of scholars and astronomers, which met in Brussels in 2009 and produced European timetables at 18°. Neither the declarations nor the committee's text were found |
| Isha 17° | **No** | Only calculators and blogs (PrayTimes, adhan's README, IslamicFinder and others) give 17°. None cites an MWL text. M3 says no major Fiqh council has accepted less than 17° for Isha, which is not the same as saying the MWL set 17° |
| Dhuhr +1 minute | **No** | It is in adhan's code only. adhan's own README describes MWL as "Fajr angle: 18, Isha angle: 17", without the minute. Not stated by the MWL, like Egypt's +1 (Decision 25) |
| High latitudes | **Yes, but secondary copies** | Resolution 6 of the MWL Fiqh Council's 9th session (Rajab 1406), reaffirmed in the 11th, divides latitudes into 45–48°, 48–66° and above 66°. It uses the nearest place where the signs can be told apart. Only copies were read (M4); the package's polar rule already cites it |

**Where MWL applies.** It is a convention named after the MWL. It is not the
official method of any country in the dataset. GB uses it as its default
"because nothing better is established", and the profile already says so.

**Conclusion for MWL.**
- No value can be marked `stated_by_authority` yet.
- Fajr 18° rests on a secondary report of MWL statements.
- Isha 17° and Dhuhr +1 rest only on calculators.
- The blocker `method muslim_world_league: parameters not reviewed` stays open,
  and there is no clear path to close it without the MWL's own text.

### Sources (MWL)

| # | Link | Note |
|---|---|---|
| M1 | https://praytimes.org/docs/calculation, https://praytimes.org/docs/methods | Lists MWL 18/17, cites no MWL text; all rights reserved (see `RESEARCH_terms_aladhan_praytimes.md`) |
| M2 | adhan 2.0.0+1 README and `calculation_method.dart` | README: 18/17. Code: plus Dhuhr +1 |
| M3 | https://www.islam21c.com/seasonal-reminders/ramadan/uk-europe-ramadan-annual-prayer-timetables/ | Shaykh Dr. Haitham al-Haddad, 2018: the MWL Fiqh Council and the 18° formula; the 2007 committee and the 2009 Brussels meeting. Secondary |
| M4 | https://shamela.ws/book/894/8349, https://www.fatawa.com/view/9733/, https://almoslim.net/node/182780 | Copies of the 1406 high-latitude resolution. Secondary |
| — | themwl.org | Searched; no page on prayer-time angles was found |

---

## Part 2: Moonsighting Committee Worldwide (`moon_sighting_committee` v1)

The dataset records a seasonal formula (`moonsighting_adhan_implementation`)
with base angles of 18°, plus Dhuhr +5 and Maghrib +3, sourced to the adhan
preset. Its note says "whether adhan's seasonal code matches the Committee's
published formula has not been checked". It has now been checked.

### What the Committee states (S1, its own page)

| Value | The Committee's text | The dataset / adhan |
|---|---|---|
| Dhuhr | 5 minutes after zenith (reasoning: about 1.5 min for the sun's disc, 1 min for a 30-mile radius, and a safety margin) | +5 ✔ |
| Maghrib | 3 minutes after theoretical sunset, for Sunnis; 17 minutes for the Ja'fari school | +3 ✔ |
| Asr | shadow factor 1 for Shafi'i, Maliki and Hanbali; 2 for Hanafi; 4/7 for Shi'a | as the profile sets it |
| Fajr and Isha, 0–55° | The 18° time is compared with the seasonal function, and the more lenient is kept: the later Fajr and the earlier Isha | adhan does the same ✔ |
| 55–60° | The seventh of the night: Fajr is the later of dawn and the last seventh; Isha is the earlier of Shafaq and the first seventh | adhan does the same from 55° ✔ |
| Above 60° | If the day is longer than 18 hours or shorter than 6, move down to latitude 60° and use the seventh of the night | **Differs.** adhan has no rule here. The package applies its own polar rule (latitude 45) only from 65.7° |
| Isha Shafaq | Red Shafaq (Ahmer) for Shafi'i, Maliki, Hanbali and Shi'a; white Shafaq (Abyad) for Hanafi; "General" (white in summer, red in winter) to avoid hardship at high latitudes | adhan has only "General" |

### The formula's coefficients

- **The Committee's site does not give them.** Searched: the method page, the
  FAQ and "About Us".
- **They are in a public gist (S3), created in 2014 by `z3bi`** (who also wrote
  adhan). It copies sections 11 and 12 of a paper signed "Engr. Syed Khalid
  Shaukat", the Committee's founder.
- **adhan's code matches the gist exactly:**
  - Fajr constants 28.65, 19.44, 32.74 and 48.1.
  - Isha "General" constants 25.6, 2.05, −9.21 and 6.14.
  - The day count starts on 21 December in the north (1 January = 11) and on
    21 June in the south.
- **The gist gives only the "General" Isha function.** The Red and White
  coefficients are not in it.

### Finding: the dataset's GB "moonsighting" profile matches none of the Committee's own options

The Committee's API (S4, linked from its own site) offers four options:

| Option | Asr | Isha |
|---|---|---|
| 0 | Hanafi | General Shafaq |
| 1 | Hanafi | White Shafaq |
| 2 | Shafi'i | Red Shafaq |
| 3 | Shia Ja'fari | — |

Our profile `GB/moonsighting` combines standard (Shafi'i) Asr with adhan's
"General" Isha. **That combination is none of the four.** By the Committee's
definition, Shafi'i users get Isha from Red Shafaq, which is usually earlier.

What remains unsettled:

- We do not have the Red Shafaq coefficients, so the size of the difference is
  not measured.
- Whether UK users of "Moonsighting" in apps expect the Committee's Shafi'i
  option or adhan's combination is not known.
- Either way, the profile and the method's name currently promise more than
  they deliver.

### Terms (Moonsighting)

| Source | Terms found | What it means |
|---|---|---|
| moonsighting.com pages (S1, S2) | No licence, terms or copyright line on the pages read | Default: all rights reserved. Cite and state facts; copy no text or tables |
| The gist (S3) | No licence; a copy by a third party of the Committee's paper | The coefficients are numbers in a formula (facts). We record their source; the paper's text is not copied |
| S4 code (client example) | **Apache-2.0** | Covers the example code only, not the times the Committee's server returns |
| S4 API outputs (`moonsighting.com/time_json.php`) | No terms found | Like AlAdhan: nothing stored or published. A private comparison would need your decision, as for Egypt B |

### Sources (Moonsighting)

| # | Link | Note |
|---|---|---|
| S1 | https://www.moonsighting.com/how-we.html | "How moonsighting.com calculates prayer times": the authority's own text |
| S2 | https://www.moonsighting.com/faq_pt.html, https://www.moonsighting.com/about-us.html | FAQ; founder Khalid Shaukat; links to S4 |
| S3 | https://gist.github.com/z3bi/638c76b69582d4f3bf89 | Copy of sections 11–12 of Shaukat's paper, with the coefficients; 2014, no licence |
| S4 | https://github.com/PrayerTimeResearch/PrayerTimeAPI | The Committee's API example, Apache-2.0; options 0–3 and the endpoint |

### Conclusion for Moonsighting

- **Stated by the Committee itself (S1):**
  - Dhuhr +5 and Maghrib +3.
  - The comparison rule with 18°.
  - The seventh of the night from 55° to 60°.
- **From the Committee's paper, through a third-party copy (S3):** the
  seasonal coefficients, matched exactly by adhan.
- **Not covered:**
  - The rule above 60°.
  - The Red and White Shafaq options.
- **The profile mismatch above** is the most important point: the profile does
  not match any option the Committee itself offers.
- **The blocker `method moon_sighting_committee: parameters not reviewed`
  stays open.**

---

## Proposals waiting for Atef's approval

None of these has been done.

1. **Done 2026-12-18 (Decision 32).** Moonsighting: record the sources in `methods.json`.
   - Origins:
     - Dhuhr +5 and Maghrib +3: `stated_by_authority` (S1).
     - The rule up to 60°: `stated_by_authority` (S1).
     - The coefficients: a new origin, `copied_from_authority_paper`, or
       `quoted_from_authority_letter` broadened to cover it (S3).
   - Give the formula an explicit scope: up to 60° only.
   - `reviewed_against_authority` stays false.
2. **Done 2026-12-18 (Decision 29), option (a):** the profile is now `GB/moonsighting_general_shafaq`, with a known disagreement recorded. Moonsighting: decide what the GB profile means. Three options:
   - **(a)** Keep it, and rename it so it does not claim to be the Committee's
     Shafi'i option (for example, "moonsighting general Shafaq").
   - **(b)** Change it to the Committee's option 2 (Shafi'i, Red Shafaq). This
     needs the Red coefficients, which we do not have, and a new method version.
   - **(c)** Make it Hanafi Asr with General Shafaq, the Committee's option 0,
     which adhan can run today.
   - Each one changes data, so it needs your choice.
3. **Moonsighting: ask the Committee** for the Red and White coefficients, the
   rule above 60°, and the terms of its API. This needs your approval; nothing
   has been sent.
4. **Done 2026-12-18 (Decision 31): Dhuhr +1 kept.** MWL: record Dhuhr +1 as `engine_preset`, Fajr 18° as
   `inferred` / secondary, and Isha 17° as `engine_preset`.
   - Decide, as for Egypt, whether to keep Dhuhr +1. No MWL source supports it.
   - The other option is a new version with Dhuhr `null` (not determined).
   - Values change only on your decision.
5. **MWL: ask the MWL** (the Islamic Fiqh Council) for the texts behind 18° and
   17°. This needs your approval; nothing has been sent.

**Release blockers stay at 9.** Neither method's blocker can close without the
authority's own text for every value.
