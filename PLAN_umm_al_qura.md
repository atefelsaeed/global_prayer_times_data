# Plan: testing the schema on Umm al-Qura (no Saudi data collected yet)

Why it is the hardest case: Miqat's Umm al-Qura is not an angle plus a fixed
interval. It is a base (18.5°, Isha 90 min, 120 in Ramadan) **plus** a
correction that moves each time onto the official calendar's value, limited to
a box around Saudi Arabia, to ±5 minutes, and to the Shafi Asr (the calendar has none
for Hanafi). The correction comes from an unofficial reconstruction (MIT) of the
calendar's website, not from the authority's own code. The schema records it as
`calculation_model: hybrid` with a `correction` component and says so in `parameter_source.note`.

Before any Saudi evidence is added:

1. Identify the **official source** of the schedule, its edition and its terms of use.
2. Decide whether comparing against the reconstruction counts as `official`
   (my view: no — it is the thing being tested; only the authority's own published
   schedule counts).
3. Settle licences: what may be stored, what only compared.

Test design (when data exists): Makkah, Riyadh, Madinah · a full year · Ramadan
and outside it · boundary dates (month and Hijri-month edges) · compared with the
official published schedule, never with a calculator alone. Evidence is per
profile, place and period, with differences per prayer.

## Updates after the closing review

- The **Ramadan rule** stays `unresolved` until its source is identified: is the
  120 minutes tied to the published Umm al-Qura calendar, or to the official
  announcement of the start of Ramadan? Miqat today uses the `hijri` package's
  month 9, which is an implementation choice, not a source.
- The **scope** stays `unverified`: the box around Saudi Arabia is Miqat's own.
- **Hanafi Asr** is computed by the base engine; the other prayers still use the
  correction. Reports must say so and must not call the result the full method.

