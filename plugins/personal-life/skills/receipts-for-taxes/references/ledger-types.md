# Ledger types

Use this file in Setup and in "Add a ledger" to shape each ledger the person needs. Every
ledger uses the same columns:

`date,vendor,amount,currency,category,source_file,direction,ask_accountant`

- `category` is a plain description from the list under each type, not a tax line.
- `direction` is `out` for spending, `in` for income.
- `ask_accountant` holds a question this row raises, or is blank. **Write the question; never
  answer it.**
- `source_file` is the archived path, `processed/<ledger>/<file>`.

## Platform statements and payout reports

Airbnb, Etsy, a payment app or a marketplace usually sends a report showing sales or bookings,
fees and the payout. For any ledger:

1. Record the gross amount as one row with `direction: in` (category: gross sales or
   bookings).
2. Record the fees as one row with `direction: out` (category: platform fees).
3. Don't record the payout. It's the gross minus the fees, and it shows up on the bank
   statement, where reconciliation matches it to these two rows.
4. Date both rows with the payout date, or the last day of the period if there isn't one.

If the report shows only the payout, record the payout as income and set
`ask_accountant: net payout, gross on platform report?`

Each type below lists what goes in it, its categories, what to flag, and the questions to add
to the "For my accountant" section of `CLAUDE.md`. These are questions only. You don't know the
person's tax situation, and the rules change.

## Defaults

### business

The person's own business or self-employment.

- **Categories:** software, supplies, equipment, travel, meals, professional fees, advertising,
  phone and internet, client payments (`direction: in`), other.
- **Flag:** meals, anything that's also used personally (phone, car, home office), equipment
  that costs more than the person told you to flag.
- **Ask the accountant:** "Which records do you want for meals, the car and the home office?"

### medical

Medical costs for the person or their household.

- **Categories:** pharmacy, doctor, hospital, dental, vision, insurance premium, statement of
  benefits, other.
- **Flag:** anything paid from an HSA or FSA (`ask_accountant: paid from HSA/FSA`), and any
  later reimbursement of a recorded cost, so nothing is counted twice.
- **Keep out of files:** diagnoses and treatment details. Vendor, date and amount are enough.
- **Ask the accountant:** "Do you want medical costs at all this year, and should HSA or FSA
  payments be listed separately?"

### personal

Everyday household spending the person tracks to stay organized. Recorded, not discarded.

- **Categories:** groceries, dining, household, services, transport, other.
- **No accountant questions** unless the person adds some.

## Common additions

### rental (one ledger per property)

A long-term rental **the person owns and files themselves**. If a trust, an LLC with its own
books, or a co-owner keeps the books, it's a "Not mine to file" hand-off, not a ledger.

- **Name:** `rental-<nickname>`, never the street address.
- **Categories:** repairs and maintenance, replacement or upgrade, supplies, utilities,
  insurance, property tax, mortgage statement, management fee, cleaning, travel to the
  property, rent received, other.
- **Rent received** comes from statements or a payment app: record it with `direction: in`.
  The vendor is `Rent` plus the unit or payment method, never the tenant's name.
- **Flag:** replacing or upgrading a major part or system of the property (roof, HVAC, water
  heater, appliance, flooring): use the category "replacement or upgrade" and
  `ask_accountant: repair or improvement?`. Small parts used in a repair aren't flagged.
  Also flag trips to the property, and send any item that could be for the person's own home
  to `needs-review/`.
- **Ask the accountant:** "How do you want repairs separated from improvements?" and "Do you
  need the mortgage interest and property tax statements, or just the totals?"

### short-term rental

A place the person rents by the night (through a platform or directly).

- **Name:** `str-<nickname>`.
- **Categories:** same as rental, plus platform fees, guest supplies, furnishings, gross sales
  or bookings.
- **Payouts:** follow "Platform statements and payout reports" above.
- **Personal use:** offer to keep `ledger/<name>-use.csv` with the header
  `from,to,use` (`rented`, `personal`, `family`, `blocked`). The person adds stays as they
  happen. Don't count or interpret the days.
- **Ownership:** if the notes say "we" or "our," ask who keeps the books before making it a
  ledger.
- **Flag:** anything that could be for the person's main home instead (`needs-review/`);
  furnishings (`ask_accountant: furnishings, how do you want these listed?`); and replacing or
  upgrading a major part or system, as for a rental.
- **Ask the accountant:** "Do you treat this as a rental or a business?", "Do you need the
  personal-use days?", "Gross payouts or the deposits?" and the rental's two questions.

### side business

A second, smaller source of income separate from the person's main business or job (a shop, a
craft, freelance work, reselling).

- **Name:** `side-<nickname>`.
- **Categories:** materials, inventory, platform and payment fees, shipping, equipment,
  software, advertising, income, other.
- **Income** from a platform or payment app: follow "Platform statements and payout reports"
  above.
- **Flag:** anything also used personally, and equipment above the amount the person sets.
- **Ask the accountant:** "Do you want this kept separate from my main business?" and "Which
  income forms should I expect from the platforms I use?"

### household employee

Payments to someone who works in the home (a nanny, a caregiver, a housekeeper paid as an
employee).

- **Categories:** wages paid, payroll service fee, reimbursements to the employee, other.
- **Record payments only.** Never calculate withholding or payroll taxes; that belongs to the
  person's payroll service or accountant.
- **Ask the accountant:** "What records do you need for my household employee?"

### charitable giving

- **Name:** `giving`.
- **Categories:** cash or card gift, non-cash gift, event or ticket with a donation part.
- **Flag:** non-cash gifts (`ask_accountant: value?`) and any gift without a written
  acknowledgment from the charity (`ask_accountant: acknowledgment?`). A thank-you letter or
  email from the charity that states the amount is an acknowledgment.
- **Ask the accountant:** "Which gifts need a written acknowledgment, and do you want non-cash
  gifts listed separately?"

## Anything else

For a ledger not listed here (a vehicle used for work, kids' care and school, a property under
renovation), create a plain ledger with the same columns. Ask the person what their accountant
needs from it, write that into `CLAUDE.md`, and use the categories the person gives you.
