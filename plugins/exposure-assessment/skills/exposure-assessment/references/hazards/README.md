# Hazard reference files

`index.json` maps names, synonyms and CAS numbers to one file per hazard. Read the index first, then only the file you need.

## Rules
- Every value names a `source` key defined in that file's `sources`, with its URL, version and date checked.
- A value you have not checked stays `null` or goes under `gaps`. Do not fill from memory.
- No ACGIH TLVs or BEIs. Keep yours in `*.local.json` (ignored by git).

## Coverage
Pilot: inorganic lead, manganese fume and compounds, isocyanates (TDI, MDI, HDI, IPDI).

## Updating an entry
1. Open each source and compare the values.
2. Edit the values, then set the source's `checked` date and the entry's `last_updated` (and the same date in `index.json`).
3. Add a line to `change_log` saying what changed, or that nothing did.
4. When a qualified IH or OEM physician has reviewed it, fill `reviewed_by` (role, not name, if you prefer), `reviewed_on` and `review_status`.
5. Run `python3 scripts/check_hazards.py` from the skill folder. It flags errors and anything not checked in 365 days.
