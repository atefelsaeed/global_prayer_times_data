# Egypt — official source research

First pass 2026-12-15; second and third passes **2026-12-17** (this file replaces the first).
Third pass: full text of S1 read in a browser, NRIAG 1448 guide, ESA monthly page, Asr check.

Status: **research only.** Nothing in `examples/` was changed and Egypt stays
`candidate`. No message was sent to any body. No table was copied: the only
times quoted below are single-day values needed to state a finding.

How pages were read: web pages through a fetch tool that returns extracted text
(not raw HTML); PDFs downloaded by that tool and their text extracted locally
with `pypdf` 6.12.1 (already installed — **nothing was installed**). Where a fetch
returned only a model summary of part of a page, that part is marked *unverified*.

## Answers in one table

| Question | Answer | Confidence | Main source |
|---|---|---|---|
| Responsible body | **Egyptian General Authority for Survey (ESA, الهيئة المصرية العامة للمساحة)**, directorate of Geodesy and Computing | High | S1, S2, S4 |
| Fajr angle | **19.5° (19°30′)** — from ESA's chairman's letter to Dar al-Ifta (1980s), quoted in S1; S1 also states it is the angle in use in 2017 | High; ESA publishes no method page itself | S1; consistent with C1 |
| Isha angle | **17.5° (17°30′)** — same ESA letter quoted in S1 | High (same source as Fajr) | S1; consistent with C1 |
| Asr | **Shafi'i (shadow factor 1)** — not stated in any text; published Asr matches it to ±0.06° | Medium (inferred) | C1 |
| Precautionary minutes | **None stated for ESA.** Published Dhuhr = solar transit, rounded (no +1/+2). The ±2-minute tamkin rules quoted in S1 are *international* recommendations (London 1984, Jeddah Fiqh Academy 1986), not ESA's practice | Medium | S1, C1 |
| 19 vs 19.5 vs 19.74 | **19.5.** 19° is the older "general practice" / range figure quoted in S1; 19.74 was an NRIAG estimate of what clock times amount to. Neither is the parameter | High | S1, C1 |
| Geographic scope | ESA: ~78 Egyptian cities (daily HTML table + monthly view). No rule for places in between | High for the list | S4 |
| Licence | **No reuse right.** ESA: copying/republishing forbidden except private non-commercial use. Dar al-Ifta: all rights reserved. NRIAG: no public licence | High | S5, S6, S3, S8 |

## Sources (all read 2026-12-17 unless noted)

- **S1** Dar al-Ifta fatwa **no. 4021**, 20 March 2017, Mufti Shawqi Allam —
  `dar-alifta.org/ar/fatwa/details/13816` ("فتوى دار الإفتاء المصرية في توقيت الفجر").
  The question comes from the head of ESA, about a complaint (citing the
  astronomy institute) asking to change Fajr. Second pass read it through a fetch
  tool (middle part only as a summary). **Third pass read the full text (~147k
  characters) in a browser and searched it**: all S1 quotes below are verbatim checks.
- **S2** Dar al-Ifta fatwa **no. 3012**, 15 June 2015, Mufti Shawqi Allam —
  `dar-alifta.org/ar/fatwa/details/13253` (the URL id is not the fatwa number).
- **S3** Dar al-Ifta prayer page and site footer — `dar-alifta.org/ar/prayer` (read 2026-12-15 and 2026-12-17).
- **S4** ESA home page and prayer-times page — `esa.gov.eg`, `esa.gov.eg/praytimes.aspx`.
- **S5** ESA terms of use — `esa.gov.eg/TERMSOFUSE.aspx`.
- **S6** ESA copyright page — `esa.gov.eg/copyrights.aspx`.
- **S7** NRIAG astronomical guide 1447 AH (2025/26), Arabic, PDF
  (`nriag.sci.eg/wp-content/uploads/2025/07/arabic2025-27-7-2025.pdf`, 95 pp.,
  created 2025-07-27); NRIAG Ramadan 2023 imsakiya PDF
  (`…/2023/03/Ramadan2023.pdf`, 31 pp.); NRIAG guides page `nriag.sci.eg/hejri-calendar/`;
  NRIAG guide **1448 AH** (`…/2026/11/arabic2026-Final-WEB.pdf`, 124 pp., created 2026-06-29).
- **S4b** ESA monthly page `esa.gov.eg/monthlymwaket.aspx`.
- **S8** NRIAG intellectual-property policy PDF (`…/2019/11/Arabic-protected.pdf`, 25 pp.).
- **S9** News, secondary only: al-Ain (2018, read 2026-12-15); search snippets of
  aawsat.com art. 1291516, arabi.ahram.org.eg 107723, elwatannews 3421165
  (the last returned HTTP 403; **not read**).
- **C1** Our own back-calculation (below). Analysis, not evidence.

## 1. Who is responsible

- **ESA is the official issuer.** S1 (answer): ESA, founded 1971, is the official
  Egyptian body competent to issue astronomical calendars containing prayer
  times. The legal basis is **presidential decree 827/1975, amended by decree 328/1983**.
  The work dates back to the Survey Department, founded in 1898. The question in S1
  calls ESA "the executive body responsible for calculating prayer times and
  publishing them in the governorates".
- S2: the faithful "must follow the calendar that ESA issues". No angles in S2.
- S4: ESA's site states that its **Geodesy and Computing directorate** computes the
  five prayers (and Eid / Duha). Footer: all rights reserved to ESA.
- **Dar al-Ifta** gives the religious ruling (S1, S2) and shows times on its site (S3).
  On 2026-12-17 its six Cairo times were **identical**, minute for minute, to ESA's
  for the same day (the times are not reproduced here). So Dar al-Ifta most likely
  **republishes ESA's times**, although its page does not say so.
- **NRIAG** computes its own tables (guide, imsakiya) and is the scientific
  institute. It is **not** the issuing authority. It thanks Dar al-Ifta in the guide
  for cooperation on crescent sighting only (S7, p.4).
- Per S9 (news, 2018), ESA's head said the decision on times is not ESA's alone:
  it is taken with Dar al-Ifta, Awqaf and al-Azhar. *Secondary.*

## 2. Method and parameters

**ESA's own basis (S1, verbatim check, third pass).** S1 tells the history of an
"investigation of prayer times" committee at the Academy of Scientific Research (1980s).
Dar al-Ifta's delegate, judge Muhammad Hasan, made naked-eye observations from August 1984
to March 1985. These matched ESA's calculations, which S1 says are made with
**Isha at a sun-centre depression of 17°30′ below the western horizon and Fajr at
19°30′ below the eastern horizon**. S1 cites this to a letter from ESA's chairman,
Eng. Muhammad Mus'ad Ali Ibrahim, to Dar al-Ifta. The letter is undated in S1; the context is 1984–87.
Related fatwas cited in S1 that endorse the current timing: no. 227/1983, no. 13 of
13/12/1987, and nos. 178 and 210 of 1997.
S1 also quotes Prof. Mervat El-Sayed Awad (Cairo University, *Majallat al-Azhar*,
April 1997): "the two values (17.5° for Isha, 19.5° for Fajr)" represent reality.

**Fajr.** S1 (question and answer): the angle **currently in use is 19.5°**, which S1 calls correct.
S1 rejects the institute's 14.7° (and a claimed 16.5°).

**Isha.** **17.5°**, from the same ESA letter. C1 agrees (17.4–17.6°).

**Where 19° comes from.** S1 quotes Sheikh Abu al-Ala al-Banna: "general practice" is
17° for Isha and 19° for Fajr. It also quotes international bodies using 18° / 17°
(London 1984, Jeddah 1986). These are the *classical or international* figures S1 uses to
defend the Egyptian timing. They are not ESA's parameters. The 2018 news figure of 19°
probably comes from this; 19.74 is NRIAG's measurement of the published times.
**19.5° / 17.5° is the operative pair.**

**Precautionary minutes (tamkin).** S1 quotes two *international* recommendations:
London 1984, +2 min to Dhuhr after the zenith; Jeddah Fiqh Academy 1986, +2 min to
Dhuhr, Asr, Maghrib and Isha and −2 min from Fajr and sunrise. S1 does **not** say that
ESA applies either. C1 shows ESA/NRIAG Dhuhr = transit (rounded) on three dates, so
**neither rule is visible in ESA's times**. Miqat's / adhan's `egyptian` preset adds
**+1 min to Dhuhr**, so it may differ from ESA by a minute at Dhuhr.
*Still unverified:* the imsak tamkin (~21.5° / 12–13 min). The browser search of S1 did
not find "21.5", so it was probably a summary error. Imsak is a fasting time, not a prayer.

**Asr.** No text states it. C1: the published Asr altitude matches **Shafi'i
(shadow factor 1)** to within 0.06° on three dates. Hanafi is ruled out (about 8° away).

**Scientific dispute (context, does not change the parameter).** NRIAG research
(since 1984 per S1) puts true dawn at ~14.6–14.7°. Dar al-Ifta rejected this in 2017 (S1).
Per S9, a court case was filed in 2017 and Awqaf told imams to keep the current time.
No change to the method was found up to 2026-12-17 (search, extended mode). Because of this
dispute, any evidence needs a `valid_until`.

### C1 — back-calculation (our analysis, 2026-12-17)

Script `tools/egypt_backcalc.py`: NOAA solar-position formulas; Cairo 30.0444 N, 31.2357 E, UTC+2, sea level.
The published times it reads are kept out of the repository (`tools/inputs/README.md`); only the derived
angles are published here. The coordinates that ESA/NRIAG use for "Cairo" are unknown, which can shift
results by ~±0.1°. Each published minute is worth ~0.2°.

| Published times read | Fajr depression | Isha depression | Sunrise alt. | Dhuhr |
|---|---|---|---|---|
| NRIAG imsakiya 1447, Cairo, 19 Feb 2026 (S7 p.59) | 19.59° | 17.39° | −0.93° | = transit, rounded |
| same, 19 Mar 2026 | 19.64° | 17.46° | −0.91° | = transit, rounded |
| Dar al-Ifta web, Cairo, 15 Dec 2026 (S3) | 19.63° | 17.50° | −0.90° | = transit, rounded |
| Dar al-Ifta = ESA, Cairo, 17 Dec 2026 (S3, S4) | 19.45° | 17.54° | −0.94° | = transit, rounded |
| NRIAG imsakiya 1448, Cairo, 8 Feb 2027 (S7, 1448 guide) | 19.47° | 17.36° | −0.84° | = transit, rounded |

"= transit, rounded": the published Dhuhr equals solar transit rounded to the nearest minute (within
±0.2 min before rounding); one date, where transit falls 0.2 min past the minute and is published rounded
down, rules out rounding up. The published minutes themselves are not reproduced.

Asr (third pass): published Asr altitude vs Shafi'i / Hanafi: 26.55° vs 26.54 / 18.42
(8 Feb 2027); 28.11° vs 28.04 / 19.16 (19 Feb 2026); 23.10° vs 23.08 / 16.64 (17 Dec 2026).

Correction, 2026-12-18: the first version of the script computed the sun's position from a time that
depended on the computer's own time zone (it ran in Cairo time). Fixed; the angles above are the
corrected ones and differ from the first ones by at most 0.02°. No conclusion changed.

- The results fit **19.5° / 17.5°**, Shafi'i Asr, a standard sunrise (−0.833°) and Dhuhr at transit.
  They fit 19.0° less well, but rounding means they cannot separate 19.5° from 19.74°.
- NRIAG's imsakiya and ESA's times appear to use the **same parameters**.
- This is `secondary_comparison` at most and raises no state (Decision 1).

## 3. Geographic scope and period

- ESA (S4): a daily HTML table of about **78 cities** (the dropdown lists ~82, four
  without rows), with columns city / Gregorian / Hijri / six times. A monthly view
  exists (S4b: a form with city and month selectors and ~150 city options, including "all
  cities"; the table loads only after a selection; no method note). No yearly file, PDF or API was seen. No
  coordinates, time zone or DST rule is published. The method gives no rule for
  places that are not listed.
- Dar al-Ifta (S3): ~80 places, daily view.
- NRIAG guide (S7): Cairo imsakiya and Eid-prayer times by governorate, for one
  year. The 1448 guide (third pass) has the same structure: a Cairo imsakiya for Ramadan
  1448 (Feb–Mar 2027) and a per-city Eid-prayer table. Its extracted text has **no method
  note**. 41 of its 124 pages are image-only and were not OCR'd.
- No geographic boundary is documented. A `geographic_scope` would stay `unverified`.

## 4. Terms of use and licence

- **ESA (S5, S6):** all site content is ESA's property under Egyptian IP law.
  S6: copying, reprinting, publishing, downloading, converting or using it "in any way" is forbidden,
  **except private non-commercial use**. Derivative works are forbidden. Violators face legal
  accountability. There is no attribution route and no permission procedure; a
  contact page exists. Neither page says whether bare times count as "content".
  **We hold no right to put ESA times in the CC BY 4.0 dataset.**
- **Dar al-Ifta (S3):** "all rights reserved". No terms page found.
- **NRIAG (S7, S8):** the guide has a legal-deposit no. 24413 and ISSN 2805-2951, and no licence.
  The IP policy (S8, appendix 1) governs **internal** research data (staff,
  contracts, theses) and gives outsiders no right of reuse.
- Consequence: the parameters themselves (19.5°, the fact that ESA is the body) are facts
  and can be described with citations. **Official timetables cannot be redistributed.**
  Whether they may even be *compared against* in a published report is a decision (below).

## Remaining gaps, and why each one is open

1. ~~Isha has no official text~~ **Closed (third pass):** 17°30′ per ESA's chairman's letter, quoted in S1.
2. **ESA publishes no method page.** 19.5° / 17.5° come from ESA's own letter, but
   only as Dar al-Ifta quotes it. The letter is from the 1980s and has no date in S1;
   S1 confirms in 2017 that 19.5° is still in use. → Only ESA can confirm the current method.
3. **Precautionary minutes**: none stated for ESA. C1 shows none at Dhuhr on three dates,
   but a month-long comparison (Decision B) is needed to be sure for every prayer.
4. **Asr rule**: inferred Shafi'i (C1), no text.
5. **Coordinates per city and rounding rule** unknown. They limit any test to ±1 min.
6. **Places outside the listed cities**: no rule.
7. **Licence**: no reuse right from any of the three bodies.
8. Not read: the Elwatan article (403); the 41 image-only pages of the 1448 guide (no OCR).

## Decisions for Atef

- **A. Parameter source — decided 2026-12-17 (Decision 22), recorded in
  `examples/methods.json` (`egyptian` v2), `countries.json` (`asr_source`) and
  `references.json` (`dar_alifta_fatwa_4021`, `esa_prayer_times`).** The question was: can the `egyptian` method now record `fajr_angle: 19.5` and
  `isha.angle: 17.5`, with `parameter_source` = "ESA chairman's letter as quoted in Dar
  al-Ifta fatwa 4021 (2017)" and `reviewed_against_authority: false` (ESA has not
  confirmed it)? Asr = Shafi'i would be recorded with origin "inferred". The `fixed_adjustments.dhuhr`
  would be marked `not_stated`, not 1. Egypt stays `candidate`.
- **B. Comparing against ESA times.** ESA allows only private non-commercial use.
  Is a **private, unpublished** comparison (our engine vs ESA, one month, a few
  cities) acceptable, with only pass/fail and differences in minutes published,
  never their times? Or nothing until there is permission? This decides
  whether the `official` axis can ever move.
- **C. Ask ESA.** Ask for (1) the method (Isha, Asr, ihtiyat, rounding, coordinates)
  and (2) reuse terms. This would be the only way to close gaps 2–5 and 7. As with
  KACST (Decision 20), this is Atef's call, and nothing has been sent.
- **D. Dhuhr +1. Decided 2026-12-18 (Decision 25):** Dhuhr is +0, origin
  `inferred_from_published_times`. This is `egyptian` v3, and v2 is kept in
  `previous_versions`. On all 5 dates in C1, Dhuhr equals transit rounded to the
  nearest minute; the preset's +1 fits none of them, and rounding up is ruled out
  by the date whose transit falls 0.2 min past the minute and is published rounded down. This is an inference: `reviewed_against_authority` stays
  false, Egypt stays `candidate`, and only the authority (C) can confirm it.
  Engine compatibility for v3:
  `verification/reports/engine_compat_2026-12-18_egypt_v3.md`.
