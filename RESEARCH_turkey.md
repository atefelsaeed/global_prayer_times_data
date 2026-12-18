# Turkey (Diyanet): the method, its source, and the terms for its tables

**Phase 2 of the plan Atef approved on 2026-12-18.** Research and documentation only. Nothing in the
dataset (`examples/`), in Miqat or in the package was changed. The proposals at
the end wait for Atef's approval.

Everything was read on **2026-12-18**, in full, in the browser. This is a
reading of the sources, not legal advice.

---

## Summary

| Question | Answer | Source | How sure |
|---|---|---|---|
| Responsible body | Diyanet İşleri Başkanlığı (the Presidency of Religious Affairs); the High Board of Religious Affairs (Din İşleri Yüksek Kurulu) and its Time Calculation Unit (Vakit Hesaplama Birimi) | T1, T5 | stated |
| Minutes added to the calculated times (temkin) | **Sunrise −7, Dhuhr +5 (after the zenith), Asr +4, Maghrib +7; none for Fajr (imsak) and Isha** | **T2**, the authority's own page | **stated by the authority** |
| Since when | A 1982 decision of the High Board, applied from 1983 | T2 | stated |
| Fajr angle | **18°** | C1 (our back-calculation), plus secondary sources | **inferred**: no Diyanet page we read states it |
| Isha angle | **17°** | C1, plus secondary sources | **inferred** |
| Asr | Standard (shadow = 1 × object, Shafi'i) | C1 | **inferred**: the Hanafi time is about 5° away |
| Fajr in the tables | `İmsak` is both the start of the fast and the start of the Fajr prayer. Outside Ramadan the Fajr adhan is called about an hour before sunrise, which is an administrative practice, not the time | T3, T4 | stated |
| Geographic scope | 869 districts in Turkey and 780 cities abroad (2025) | T1 | stated |
| Terms for its tables and API | Website: "© 2021 … Her hakkı saklıdır" (all rights reserved). API: an account by signed form (T8). The form grants **no licence** for the times: it does not mention reuse, storage, attribution or redistribution | T5, T6, T8 | stated: no right to reuse is given |

**Effect on the dataset:** this matches method `turkey` v1 exactly:
- Fajr 18°, Isha 17°.
- Fixed minutes: sunrise −7, Dhuhr +5, Asr +4, Maghrib +7.

Nothing needs to change. The minutes are now sourced to the authority's own
text, not to the adhan preset. The angles are inferred only.

---

## Sources

| # | Link | What it holds |
|---|---|---|
| T1 | https://kurul.diyanet.gov.tr/tr/faaliyetler/2020-2025/ibadet-vakitleri-dini-gun-ve-gecelerin-tespiti/namaz-vakitleri-takvim-calismalari | Activity report of the High Board, 2020–2025. Times are calculated from the sun's apparent motion and religious-law criteria. It gives the number of places and the official addresses |
| T2 | https://vakithesaplama.diyanet.gov.tr/temkin.php | "İbadet vakitlerinde temkin": the 7/5/4/7 minutes, none for imsak and Isha, and the 1982 decision applied from 1983 |
| T3 | https://vakithesaplama.diyanet.gov.tr/imsak.php | "İmsak vakti": imsak is the first appearance of true dawn, the more cautious opinion. It gives **no angle** |
| T4 | https://vakithesaplama.diyanet.gov.tr/sabah_ezani.php | Imsak marks the start of the fast and of Fajr; the earlier Fajr adhan outside Ramadan is administrative |
| T5 | https://vakithesaplama.diyanet.gov.tr/vakit_kiyaslamalari.php | Diyanet's own coordinates: Ankara 39.938 / 32.848, Istanbul 41.012 / 28.974 and others. Footer of the site: all rights reserved |
| T6 | https://awqatsalah.diyanet.gov.tr/ | Official REST API. Access needs a request form; there are request quotas; the sample code on GitHub (`DinIsleriYuksekKurulu/AwqatSalah`) is MIT |
| T7 | https://namazvakitleri.diyanet.gov.tr/tr-TR/9206/ankara-icin-namaz-vakti, and the diyanet.gov.tr home page | The published Ankara times used in C1. Read only, not stored in the dataset |
| T8 | https://awqatsalah.diyanet.gov.tr/files/b8ed95e5-95fc-4635-9c40-406caeeddc1d.pdf (downloaded with Atef's approval on 2026-12-18; 1 page, 472,239 bytes, sha256 `3598ea67…f58758`; not kept in the project) | "Awqat Salah Rest Api İstek ve Taahhüt Formu": the API request and undertaking form, in Turkish and English |
| S1 | Secondary sources found by web search: prayertimesnearme.com, hatirlaislam.com, vaktime.com, and the critical documents of namazvakti.com and turktakvim.com | They repeat 18°/17°. The critics say 19° with temkin is right and the 1983 change was wrong. They are not the authority |

Searched for without success:
- **A Diyanet page that states the angles.** None of the pages read on
  vakithesaplama (definitions, imsak, temkin, comparisons, FAQ, diagrams) gives
  them, and none of the 73 articles listed under "Makaleler" covers them.
- **The 1982 decision itself.** Its full text was not found.

---

## C1 — back-calculation (our analysis, 2026-12-18)

The script is `tools/turkey_backcalc.py`. It uses the NOAA formulas, Diyanet's
own Ankara coordinates (T5), and UTC+3. It first removes the temkin exactly as
T2 states it. One published minute is worth about 0.15–0.25°.

| Date (2026) | Fajr | Isha | Sunrise | Sunset | Dhuhr − transit (min) | Asr altitude | Shafi'i | Hanafi |
|---|---|---|---|---|---|---|---|---|
| 15 Jan | 18.00° | 16.82° | −0.75° | −0.70° | 5.0 | 19.69° | 19.62° | 14.72° |
| 21 Mar | 18.02° | 16.83° | −0.79° | −0.75° | 5.2 | 28.74° | 28.68° | 19.47° |
| 15 Apr | 17.94° | 16.88° | −0.87° | −0.68° | 5.3 | 32.30° | 32.34° | 21.19° |
| 21 Jun | 17.99° | 17.00° | −0.85° | −0.88° | 4.6 | 37.66° | 37.65° | 23.53° |
| 1 Aug | 18.05° | 17.23° | −0.83° | −0.94° | 5.0 | 35.35° | 35.47° | 22.59° |
| 23 Sep | 18.03° | 17.26° | −0.83° | −1.13° | 5.0 | 28.35° | 28.50° | 19.39° |
| 18 Dec | 18.06° | 16.91° | −0.82° | −0.77° | 4.9 | 18.46° | 18.49° | 14.07° |

What it shows:
- **Fajr:** 18.0° within ±0.06°.
- **Isha:** 17° within ±0.3°. That is about one minute of rounding; Diyanet's
  exact rounding is not known.
- **Sunrise and sunset:** the standard horizon (−0.83°) once the 7 minutes are
  removed, so the temkin is applied as T2 says.
- **Dhuhr:** transit + 5 minutes.
- **Asr:** Shafi'i within 0.15° after the 4 minutes are removed. Hanafi is
  4.4–14° away.
- **Limits:**
  - This is `secondary_comparison` at most and raises no state (Decision 1).
  - It is one city, Ankara, and the dates are all in 2026.

---

## Terms

| Use | Answer | Based on |
|---|---|---|
| Copy Diyanet's tables or times into the dataset or a public repo | **No.** The site says all rights reserved | T5 |
| Read published times to work out angles, as in C1, and publish only the derived angles | Same as Egypt C1. Published facts read by us, analysed, and not republished | T5, T7 |
| A private comparison against Diyanet times, the Egypt "B" model | **Not decided for Turkey.** B was approved for Egypt. Turkey would need the same decision and the same conditions | Atef's decision B, 2026-12-18 |
| Use the official API (T6) | Only by signing the form (T8), which Atef would have to do in his own name. It gives access, not a right to reuse the times. Not needed for this research | T6, T8 |

### The API form (T8), read 2026-12-18

**What it asks.** The applicant signs and emails it to
dinisleriyk@diyanet.gov.tr, giving name, national ID number, contact address,
phone, email, and a description of the app.

**What the signer commits to:**

1. Not to share the username and password with third parties.
2. To avoid requests that may harm the system.
3. To accept the courts of Ankara for any dispute.
4. To consent to their personal data being processed under KVKK, Turkey's
   data-protection law.
5. To accept that Diyanet may end access unilaterally.

**What it does not say.** Nothing about a licence for the times; nothing on
storing, redistributing, attribution or commercial use.

**What follows:**

- The API gives **access**, not **a right to reuse**. Signing the form would not
  let us store or publish Diyanet's times. The website's "all rights reserved"
  still applies to the times themselves.
- Signing means giving a national ID number and accepting Ankara courts.
  - Both are Atef's personal decision.
  - Neither is needed for this research: the published pages were enough for
    C1.
- **Not read:** the API usage guide ("Web Api Rest Servisi Kullanım
  Kılavuzu"), a second PDF on the same site. It is technical, and reading it
  would need another download approval.

---

## Known disagreement (not an authority)

- **What the critics say.** Publishers of the "Türkiye Takvimi" (S1) hold that
  before 1983 imsak was computed at 19° with temkin. They call the 1983 rule
  (18°, no temkin at imsak) wrong. One newspaper report says it moved imsak in
  Ankara about 20 minutes later.
- **Where Diyanet stands.** T2 confirms that a 1982 decision of the High Board,
  applied from 1983, moderated the temkin. It says imsak and Isha have none.
- **Proposal.** Record this as a `known_disagreement` for TR, with the date of
  the change. It changes no state.

---

## Proposals waiting for Atef's approval

None of these has been done.

1. **Done 2026-12-18 (Decision 28).** Record the source of the `turkey` method in `examples/methods.json`.
   - `parameter_source.origin`:
     - the four minutes `stated_by_authority`, citing T2;
     - the angles and Asr `inferred_from_published_times`, citing C1.
   - `reviewed_against_authority` stays **false**, because the angles are not
     stated by Diyanet.
   - Also record the Asr standard in the TR profile, with its origin, as was
     done for Egypt.
   - The values do not change, so there is no new version (v1 stays).
   - New origin value: `stated_by_authority` is not in the list
     `derive_status.py` accepts. Adding it means a small schema change.
     Alternative: use `quoted_from_authority_letter` broadened to "authority
     text".
2. **Done 2026-12-18 (Decision 28).** Add references to `examples/references.json`: `diyanet_temkin` (T2), and
   `diyanet_prayer_times` (T7, all rights reserved), both with
   `may_store_values_in_dataset: false`.
3. ~~Read the API form.~~ Done, 2026-12-18 (T8): it gives no right to reuse
   the times. Registering is not proposed.
4. **Ask Diyanet for the angles and the terms**, like decision C for Egypt.
   Since the API form gives no licence, this is also the only way to learn
   whether a comparison may be published.
   - This would be the only way to make the angles `officially_confirmed`.
   - The site gives vakithesaplama@diyanet.gov.tr.
   - It needs your approval; nothing has been sent.
5. **Done 2026-12-18 (Decision 33).** Record the disagreement described above.

The blocker `method turkey: parameters not reviewed against the authority`
**stays open**:
- The minutes are now stated by the authority.
- The angles are only inferred.
