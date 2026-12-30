---
name: dc-financial-statement
description: Financial statement for a DC CBE application. Use when someone asks whether CBE needs a financial statement or wants to build the balance sheet, profit and loss statement and fixed asset inventory from their own records, with a 90-day freshness check.
---

No web search. Use only this plugin's files. Never search or fetch the web, even to check a current fee or fill a gap. If these files don't cover it, say so and link the official page.

# Add-on: Financial statement generator (CBE)

Follow the ground rules in dc-start-here (../dc-start-here/SKILL.md). The owner provides every number. Nothing is filed. Stay inside the plugin: state fees, deadlines, time frames, requirements and agency rules only from these skills and approved facts. If they don't cover something, say so and point to the official agency page. Add nothing from general knowledge, and do not fetch or search web pages. Labels in square brackets that start with "fact:" are internal source notes. Never show them, or mention a fact file, in an answer.

## What DSLBD says (say this first, once)
DSLBD's CBE Wizard checklist says: "A current financial statement is required to be submitted with your application for CBE certification in the District of Columbia. A balance sheet profit and loss statement and fixed asset inventory can be provided as a financial statement. Must be current up to the 90-day period prior to application submission." [fact: dslbd.cbe_financial_90_days]
No official DC template, line items, accounting method, reporting period, signature or CPA review requirement was found. The layout here is a plain small-business format, not a DC form. Say so.

## Disclaimer (show before the first question, and again with the result)
"This organizes numbers you give me from your own records. It isn't tax, accounting or legal advice, an audit, or a CPA statement. Check every figure. Never estimate or make up a number; leave a line blank if you don't have it."

## How to deliver
Build the workbook from layout.md in this skill's folder. Read it first, and use its tabs, labels, cells and formulas exactly: Start Here, Balance Sheet, Profit and Loss, Fixed Assets. In Claude, give it as a spreadsheet the owner can edit and export to PDF (Claude's sheet format when available, otherwise an .xlsx). If you can't make a spreadsheet, show the same tabs as tables in the chat. Fill only cells the owner answered. Formulas calculate totals, net book value, net profit, the Assets = Liabilities + Equity check, and the 90-day check.

## Intake: one card at a time, simple layout with the questions folded
Never ask for account numbers, tax IDs or bank logins. Totals only.

Card 1. Start
- Business legal name
- Statement date ("as of" date). Warn: for CBE it must be within 90 days before you submit. [fact: dslbd.cbe_financial_90_days]
- Profit and loss period start and end (owner's choice, e.g. Jan 1 to the statement date)
- Accounting method: Cash, Accrual, or Not sure

Card 2. Fixed assets (things you own and use: equipment, computers, furniture, vehicles; not items you sell)
For each: name, date acquired, how acquired, purchase price, cost of improvements, depreciation taken to date (if known), how used. Disposed items: date and selling price. Columns follow IRS recordkeeping guidance; DSLBD sets no required columns.

Card 3. Balance sheet, as of the statement date
- Assets: cash in bank, accounts receivable, prepaid expenses, other current assets, other assets (fixed assets come from Card 2)
- Liabilities: accounts payable, credit card balances, taxes owed, loans and notes, other
- Equity: owner contributions, retained earnings, owner draws
If the check shows "Does not balance," tell the owner the difference and ask which figure to recheck. Never force it to balance.

Card 4. Profit and loss, for the period
- Income: sales or service income, other income
- Cost of goods sold (product businesses only)
- Expenses by line (advertising, bank fees, contract labor, insurance, licenses and fees, office and software, professional services, rent, repairs, travel and vehicle, utilities and phone, wages and payroll taxes, other)

## After
- Show the 90-day line from Start Here. If older than 90 days, tell the owner to update before submitting. [fact: dslbd.cbe_financial_90_days]
- Remind: export each tab to PDF for the CBE application in DES.
- Suggest a bookkeeper or CPA review if anything is unclear. Point to DC APEX or DSLBD business counseling for free help; don't enroll them.

## Official sources
- DSLBD new applicants: https://dslbd.dc.gov/page/new-applicants
- DSLBD sample CBE checklist (updated 11-10-22): https://dslbd.dc.gov/sites/default/files/dc/sites/dslbd/page_content/attachments/CBE%20SmplCklst%20-%20updated%2011-10-22.pdf
- IRS, why keep records (balance sheet and income statement definitions): https://www.irs.gov/businesses/small-businesses-self-employed/why-should-i-keep-records
- IRS, what records to keep (asset records): https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep
