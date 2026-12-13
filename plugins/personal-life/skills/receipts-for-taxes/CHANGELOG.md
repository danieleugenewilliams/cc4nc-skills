# Changelog: receipts-for-taxes

## 1.1.0 (2026-12-14)

Your ledgers now fit your life instead of a fixed three.

- Setup reads your notes ("I own a rental," "I have a side business") and proposes your
  ledgers: business, medical and personal by default, plus any you need. It shows the folder
  layout and waits for your OK before creating anything.
- New `references/ledger-types.md`: rental (one per property), short-term rental, side
  business, household employee and charitable giving, each with categories, what to flag and
  the questions to ask your accountant. Anything else gets a plain ledger.
- Notes can add ledgers and stricter approvals, never loosen the Never list.
- Receipts that could belong to two ledgers are asked about once, never guessed. Splits are
  recorded only when you give the amounts.
- New `direction` and `ask_accountant` columns. The skill writes questions for your
  accountant; it never answers them. Version 1.0 ledgers can be upgraded with your OK.
- "Add a ledger" when your life changes mid-year.
- Choose one drop folder per ledger, or a single `inbox/` that Claude sorts.
- Statement reconciliation records income (rent, payouts, sales) to the right ledger.
- `scripts/drain.sh` drains `inbox/` and any folder named after a ledger, and says how many
  files it left because they were still copying.
- Platform statements and payout reports (Airbnb, Etsy, payment apps) are recorded as gross
  plus fees, and reconciliation matches the net deposit to them instead of adding it again.
- Rent rows never carry a tenant's name.

Fixed:

- `scripts/drain.sh` on Linux: it read `stat -f` first, which on Linux prints changing
  filesystem numbers, so it skipped files at random. macOS was not affected.
- Clearer about where it runs: Claude Code, or the Claude desktop app with your tax-year
  folder connected. A plain chat can't keep the folder.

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
