# tools/inputs

The back-calculation scripts read published prayer times from local JSON files
here. **Those files are not in the repository**: the times belong to their
publishers, and their terms do not let us redistribute them.
`.gitignore` excludes `*.local.json`.

To run a script, read the times yourself from the source, and write them in the
format below.

## `egypt_published_times.local.json`

Used by `tools/egypt_backcalc.py`. Sources (see `RESEARCH_egypt.md`):

- **NRIAG imsakiyas:** 1447, guide page 59; and 1448.
- **Dar al-Ifta's prayer-times page** (S3), which shows the same times as ESA's
  page (S4).

```json
{
  "pass1": [
    {"source": "…", "date": [2026, 2, 19], "fajr": "HH:MM", "isha": "HH:MM", "sunrise": "HH:MM or null", "dhuhr": "HH:MM or null"}
  ],
  "pass2": [
    {"source": "…", "date": [2027, 2, 8], "fajr": "HH:MM", "sunrise": "HH:MM", "dhuhr": "HH:MM", "asr": "HH:MM", "isha": "HH:MM"}
  ]
}
```

The dates used are those listed in `RESEARCH_egypt.md`, section C1. All times
are local Cairo time (UTC+2).

## `turkey_published_times.local.json`

Used by `tools/turkey_backcalc.py`. Source: Diyanet's page for Ankara,
https://namazvakitleri.diyanet.gov.tr/tr-TR/9206 (its yearly table). The dates
are those listed in `RESEARCH_turkey.md`, section C1. All times are local
Turkish time (UTC+3), as Diyanet prints them, with the temkin included.

```json
{
  "rows": [
    {"date": [2026, 1, 15], "imsak": "HH:MM", "gunes": "HH:MM", "ogle": "HH:MM", "ikindi": "HH:MM", "aksam": "HH:MM", "yatsi": "HH:MM"}
  ]
}
```
