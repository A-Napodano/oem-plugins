# Handout format

`build_handout.py render` puts a handout JSON into `assets/handout-template.html`. The page then draws everything in the browser, so changing the JSON (or the template) is all it takes to change the handout.

## Top level

```json
{
  "id": "handout-kenya-2026-12-17",          // key for edits saved in the browser
  "filename": "travel-health-plan-kenya",    // name used by "Download copy"
  "title": "Your Travel Health Plan: Kenya",
  "subtitle": "Prepared for Traveler A · Feb 6, 2027 to Feb 20, 2027",
  "clinic": {"name": "Travel Medicine Clinic"},
  "generated": "2026-12-17",
  "prepared_by": "",
  "facts": [{"label": "Destinations", "value": "Kenya"}],
  "sections": [ ... ],
  "footer": {"contact": "Questions? Call ...", "disclaimer": "optional, replaces the default"}
}
```

## Sections

```json
{"id": "malaria", "title": "Malaria prevention", "icon": "🦟", "include": true, "blocks": [ ... ]}
```

`include: false` starts the section hidden (the clinician can turn it on in **Sections**). Order in the array is the starting order.

## Blocks

Text fields accept `**bold**` and `[label](https://link)`. Everything else is escaped.

| type | fields | shows |
|---|---|---|
| `p` | `text` | a paragraph |
| `list` | `items` | bullet list |
| `callout` | `title`, `text`, `tone` (`""`, `warn`, `danger`, `ok`) | colored box |
| `checklist` | `items` | checkboxes the traveler can tick; ticks are kept in the browser |
| `table` | `columns`, `rows` | a table |
| `vaccines` | `rows`: `name`, `why`, `status`, `note` | vaccine table with a plan pill and a clinician dropdown (hidden in print) |
| `malaria_calc` | `drug`, `arrive`, `leave` (YYYY-MM-DD) | medicine picker, dates, and start / last-dose calendar |
| `sources` | `items`: `label`, `url`, `retrieved` | small source list |

Vaccine `status` values: `recommended`, `given`, `consider`, `uptodate`, `notneeded`, `declined`.

Malaria `drug` values: `atovaquone-proguanil`, `doxycycline`, `mefloquine`, `chloroquine`, `primaquine`, `tafenoquine`. The calendar uses the latest start day and the days to continue after leaving from `references/pre-travel-consult.md`. It never shows a dose.

## What the clinician can do in the browser

- **Edit text**: every outlined bit of text becomes editable.
- **Sections**: hide, show and reorder.
- **Vaccine plan**: dropdown per row.
- **Text size**: four steps, also used for print.
- **Print / save PDF**: letter size; the toolbar, dropdowns and controls are hidden; links print with their address.
- **Download copy**: saves a new HTML file with all edits inside it. Use this to keep a final version or to email it.
- **Reset**: clears this browser's edits for this handout.

Edits are kept in the browser's local storage under the handout `id`. They do not leave the computer. A downloaded copy carries its edits in the file.

## Custom looks

Colors and fonts are CSS variables at the top of the template (`--accent`, `--ink`, and so on). Put a clinic logo in by editing the header in the template or adding an `<img>` with a `data:` URL. Keep the file self-contained (no outside scripts or fonts) so it works offline and on locked-down networks.

## Other languages

Translate the JSON text fields, keep the `id`s and block types, and render again. Have a qualified medical interpreter review the translation before giving it to a patient. The toolbar labels are in the template.
