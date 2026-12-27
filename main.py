"""Clean Sheet Desk: the whole shift."""

from pathlib import Path

line = """Clean Sheet Desk, which sells: Cleaned CSV files with a change log, duplicate list, and unfixed rows flagged.
The job: Clean this sample in ten minutes: ' ANA R. , 4 Mar 2026, $1,200' twice, plus 'Bob ?, soon, ?'. Return cleaned rows, a duplicate list, and an unfixed list. Done well if dates are\u2026
The work: Cleaned rows (name, date, amount, flag): / ANA R., 2026-03-04, 1200, / ANA R., 2026-03-04, 1200,\u2026
The Shift Lead, 69 out of 100: Row 1 ends with a stray comma after 1200, so its flag column reads as a blank error. Make the empty flag explicit, or drop the comma, and send it again.
The work again: Cleaned rows (name, date, amount, flag): / ANA R., 2026-03-04, 1200, / ANA R., 2026-03-04, 1200, DUPLICATE of row 1 / Bob ?, ?, ?, UNFIXED / Duplicate list: / Row 2 duplicates row 1 exactly after cleaning\u2026
The Shift Lead, 71 out of 100, sent back: Row 1 still ends with a stray comma after 1200, and the flag column is still blank. Drop the comma or write the flag as empty, then send it again."""
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
