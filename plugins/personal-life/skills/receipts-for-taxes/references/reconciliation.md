# Reconciling a bank statement

The statement is the bank side: what actually cleared. The ledgers (and, if the person uses
one, their accounting software, read-only) are the book side: what was recorded.

## Steps

1. **Oldest first.** If several statements are waiting in `statements/`, take the oldest. If
   there are many, do a few and say how many remain.
2. **Read every transaction** for each account in the file (one PDF can hold checking and
   savings). Capture date, description, amount and direction. A trailing minus or a falling
   running balance means money out. Skip beginning and ending balance rows.
3. **Classify each line** using `classification.md`.
4. **Match** each line against the ledgers on amount, a date within a few days, and a similar
   vendor or description. Internal transfers, card payments and savings contributions are
   matched and set aside: never spending, never a gap.
5. **Personal lines with no ledger row:** add them to `ledger/personal.csv`. The bank line is
   the row (`source_file` is the statement). If a filed receipt matches later, it does not
   become a second row.
6. **Write the report** to `reports/<statement-name>-reconciliation.md`:

   ```markdown
   # Reconciliation: <account owner> <account type>, <period>

   ## Matched (<n>)
   ## On the statement, not in the ledgers (<n>)
   ## In the ledgers, not on the statement (<n>)
   ## Corrections (<n>)
   - Duplicates: recorded more times than the bank shows
   - Owner's draw booked as an expense
   - Something filed in the wrong person's or entity's books
   ## Set aside (<n>)
   - Transfers, card payments, savings contributions
   ```

   Use the last four digits of an account at most. Never copy full account numbers into the
   report.
7. **List corrections. Never make them.** The person or their accountant decides.
8. **Archive** the statement to `processed/statements/` with a non-colliding name (banks reuse
   one file name every month).
9. **Reply** with the account, the period and the count in each list.
