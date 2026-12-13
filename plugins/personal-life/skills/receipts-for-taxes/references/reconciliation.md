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
   matched and set aside: never spending, never a gap. Paychecks from a job are set aside
   too, unless the person asked to record them.

   **Net payouts.** A platform deposit (Airbnb, Etsy, a payment app) is usually the gross
   amount minus fees. If the ledger has an income row and fee rows from the same payout
   report, and income minus fees equals the deposit (within a few days), it's matched.
   Never add the deposit as a new row on top of them.
5. **Lines with no ledger row:**
   - **Personal lines:** add them to `ledger/personal.csv`.
   - **Income for one of the person's ledgers** (client payments, rent received, short-term
     rental payouts, side-business sales) with no matching row, after the net-payout check:
     add them to that ledger with `direction: in`. For rent, the vendor is `Rent` plus the
     unit or payment method (`Rent, unit A`), never the tenant's name.
   - **Anything else** (a rental's insurance paid by autopay, a business charge with no
     receipt): list it under "On the statement, not in the ledgers" with the ledger it likely
     belongs to, and ask the person whether to record it from the statement.

   The bank line is the row (`source_file` is the archived statement,
   `processed/statements/<file>`). If a filed receipt matches later, it does not become a
   second row.
6. **Write the report** to `reports/<statement-name>-reconciliation.md`:

   ```markdown
   # Reconciliation: <account type> ...<last four>, <period>

   ## Matched (<n>)
   ## Recorded from the statement (<n>)
   ## On the statement, not in the ledgers (<n>)
   ## In the ledgers, not on the statement (<n>)
   - Receipts paid by card belong on that card's statement; mark them
     "paid by card" instead of treating them as gaps
   ## Corrections (<n>)
   - Duplicates: recorded more times than the bank shows
   - Owner's draw booked as an expense
   - Something filed in the wrong person's or entity's books
   ## Set aside (<n>)
   - Transfers, card payments, savings contributions, paychecks
   ```

   Use the last four digits of an account at most. Never copy full account numbers into the
   report.
7. **List corrections. Never make them.** The person or their accountant decides.
8. **Archive** the statement to `processed/statements/` with a non-colliding name (banks reuse
   one file name every month).
9. **Reply** with the account, the period and the count in each list.
