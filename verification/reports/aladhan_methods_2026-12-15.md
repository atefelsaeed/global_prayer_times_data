# AlAdhan `/v1/methods`: read on 2026-12-15 (summary)

> Edited 2026-12-18 before publication. The table of values copied from the API
> was removed, because AlAdhan gives no licence for its API outputs
> (`RESEARCH_terms_aladhan_praytimes.md`). This summary keeps what was learned,
> and the sources.

- **Source:** https://api.aladhan.com/v1/methods. It is public JSON, with no
  licence or terms field in the response.
- **Terms:** https://aladhan.com/credits-and-terms, read 2026-12-18. It gives no
  licence and no permission for any specific use.
- **Role:** a `secondary` reference with no verification authority
  (`examples/references.json`).
- **How it was read:** through a web-fetch tool that returned an extracted
  rendering, twice, independently (24 entries). Nothing from it is stored in
  the dataset.

## What was learned

- **Ramadan.** No entry mentions it, so the response says nothing about how
  AlAdhan treats Umm al-Qura's Ramadan Isha, or whether it applies the official
  correction.
- **A missing key is not zero.** It means `not_stated`, and is never read as "no
  adjustment".
  - Example: AlAdhan's Turkey entry lists no fixed minutes, while adhan's preset
    and Diyanet's own text (`RESEARCH_turkey.md`) have them.
  - So the two calculators define "Turkey" differently.
- **Morocco.** The entry is AlAdhan's definition, not evidence of Morocco's
  official rule.
- **Value types matter.** Isha and Maghrib are angles (numbers) in some entries
  and `"N min"` strings in others. `tools/derive_status.py` reads them by type
  and refuses anything else; its test cases use invented values of the same
  shapes.
- **Moonsighting.** The entry gives only `shafaq: general`, with no angles.
- **Independence.** AlAdhan calculates with PrayTimes.org's methods, so it is not
  independent of PrayTimes.
