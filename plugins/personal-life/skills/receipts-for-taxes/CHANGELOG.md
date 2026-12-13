# Changelog: receipts-for-taxes

## 1.0.1 (2026-12-13)

- Released under the MIT license. No changes to how the skill works.

## 1.0.0 (2026-12-09)

First public version. Generalized from the bookkeeping worker Daniel Williams has run on his
own receipts since August 2026, with every personal detail removed.

- Setup asks the three questions only you can answer and writes them to `CLAUDE.md`.
- Sorts receipts by what they are (business, medical, personal), not where they landed.
- Duplicate check by vendor, date and amount, never by file name.
- "Not mine to file" hand-offs and a needs-review folder that asks once.
- Statement reconciliation with four lists; corrections are listed, never made.
- Accountant package limited to what your accountant asked for.
- `scripts/drain.sh`: never overwrites, skips hidden files, waits for files still copying.
