# Templates

- `AR25-50-memo-template.dotx`: AR 25-50 memorandum template (user-supplied, personal metadata removed). Used by `scripts/build_memo.py`; pass `--template` for another.
- `slide-template.pptx`: plain 16:9 starter (navy theme, Calibri, "Blank" layout). Used by `scripts/build_slide.py` by default.

## Using your organization's templates

1. Memo: save the unit's `.dotx` here, or pass `--template path.dotx`. It must keep the AR 25-50 structure (office symbol/date table, MEMORANDUM FOR and SUBJECT lines, "Memo Body Style" numbered paragraphs, signature block, letterhead in the first-page header).
2. Slide: replace `slide-template.pptx` with the unit's `.pptx` or `.potx`, or pass `--template`. Set the theme colors (dk2 = primary, lt2 = tint) in the template, or pass `--palette`. If the master has a banner or logo, keep content clear of it with `--margins L,T,R,B` (inches) and pick a layout with `--layout`. Always open the result in PowerPoint and check it.
