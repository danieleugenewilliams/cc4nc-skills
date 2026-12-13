# Classifying receipts and statement lines

Classify by **what the transaction is**, never by which folder it landed in or whose account
it sits in. One account often pays business, personal and other people's items.

The person's ledgers are listed in `CLAUDE.md` under "My ledgers." Each one's shape is in
`ledger-types.md`.

## Receipts

| What it is | Examples | Goes to |
|---|---|---|
| Business | Software, supplies, travel or meals for the person's own business | `ledger/business.csv` |
| Medical | Pharmacy, clinic, hospital, dental, vision, statements of benefits | `ledger/medical.csv` |
| Personal | Groceries, a personal meal, lawn or cleaning service, household items | `ledger/personal.csv` |
| Another ledger the person set up | A repair at their rental, guest supplies for their short-term rental, materials for their side business | That ledger |
| Not mine to file | Whatever `CLAUDE.md` lists (a trust's rental, a spouse's business, reimbursed expenses) | Where `CLAUDE.md` says. No ledger row. |

Personal expenses are **recorded, not discarded**: the person tracks them to stay organized.

When a receipt could reasonably belong to two ledgers (a hardware-store receipt for the house
or the rental, a lunch that's personal or for the side business), it goes to `needs-review/`.
Ask once, naming both ledgers.

## Statement lines

| Class | What it means | Counts as spending? |
|---|---|---|
| Business income | Money the business earned (client payments, payouts) | No (income) |
| Paycheck from a job | Wages deposited by an employer | No. Set aside unless the person asks to record it |
| Business expense | A real cost of the business | Yes |
| Owner's draw | The owner taking money out of the business for themselves | **No.** It's equity, not an expense |
| Income for another ledger | Rent received, short-term rental payouts, side-business sales | No (income for that ledger) |
| Expense for another ledger | A cost belonging to a rental, short-term rental or side business | Yes, in that ledger |
| Personal expense | A personal cost | Yes, in `personal.csv` |
| Medical expense | A medical cost paid from this account | Yes, check against `medical.csv` |
| Internal transfer | Money moving between the person's own accounts | No. Nets to zero |
| Card payment or loan payment | Paying a credit card, a loan or a mortgage | **No.** The spending already happened on the card; a mortgage statement is a document for the accountant |
| Savings or investment contribution | Money moved to savings, a 529, a brokerage | No |
| Not mine to file | Items `CLAUDE.md` assigns elsewhere | Report only |

The two mistakes that matter most:

1. **A card payment counted as spending** double-counts everything bought on the card.
2. **An owner's draw booked as an expense** overstates costs. Flag it as a correction for the
   person and their accountant. Never fix it yourself.

Moving money from a side business or rental account to a personal account is a transfer or a
draw, not spending. Report it; don't decide which.
