# receipts-for-taxes 1.1.0 (2026-12-14)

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
- Clearer about where it runs: Claude Code, or the Claude desktop app with your tax-year
  folder connected. A plain chat can't keep the folder.

Fixed:

- `scripts/drain.sh` on Linux: it read `stat -f` first, which on Linux prints changing
  filesystem numbers, so it skipped files at random. macOS was not affected.

## Install

Read every file before you install. The skills library page's Share with Claude button writes a
prompt that has Claude read them with you first.

- **Claude desktop app:** download `receipts-for-taxes-v1.1.0.zip` below, add it as a skill in Claude's
  settings, and use it in Cowork with your folder connected.
- **Claude Code:**

  ```
  /plugin marketplace add danieleugenewilliams/cc4nc-skills#v1.1.0
  /plugin install personal-life@cc4nc-skills
  ```

Files: https://github.com/danieleugenewilliams/cc4nc-skills/tree/v1.1.0/plugins/personal-life/skills/receipts-for-taxes
