# Financial statement layout

Build one workbook with four tabs, in this order: Start Here, Balance Sheet, Profit and Loss, Fixed Assets. Use the exact cells, labels and formulas below. Shade the cells the owner fills in yellow and the formula cells grey. Format money cells as dollars and date cells as dates. Fill only cells the owner answered. Leave the rest blank.

## Tab 1: Start Here

| Cell | Content |
|---|---|
| A1 | Financial Statement |
| A2 | Balance Sheet, Profit and Loss, Fixed Asset Inventory |
| A3, B3 | Business legal name, owner's answer |
| A4, B4 | Statement date (as of), owner's date |
| A5, B5 | Profit and loss period start, owner's date |
| A6, B6 | Profit and loss period end, owner's date |
| A7, B7 | Accounting method, owner's answer |
| A8, B8 | Prepared by (name and title), owner's answer |
| A10 | CBE 90-day check [fact: dslbd.cbe_financial_90_days] |
| B10 | `=IF(B4="","Enter the statement date above",IF(TODAY()-B4>90,"OLDER THAN 90 DAYS: update before your CBE submission","Current: "&TEXT(90-(TODAY()-B4),"0")&" days left in the 90-day window"))` [fact: dslbd.cbe_financial_90_days] |
| A11 | Balance check |
| B11 | `='Balance Sheet'!B30` |
| A14 | How to use |
| A15 | 1. Fill only the yellow cells with numbers from your own records (bank statements, invoices, receipts, loan statements). |
| A16 | 2. Leave a line blank if it does not apply. Never estimate or make up a number. |
| A17 | 3. Grey cells calculate themselves. Do not type over them. |
| A18 | 4. DSLBD's CBE Wizard says: "A balance sheet profit and loss statement and fixed asset inventory can be provided as a financial statement. Must be current up to the 90-day period prior to application submission." |
| A19 | 5. Export each tab to PDF for your CBE application in DES. |
| A21 | Disclaimer: This template organizes figures you provide. It is not tax, accounting or legal advice, not an audit, and not a CPA-prepared statement. Check every figure against your records. Prepared with DC Business by Valet Elements LLC. |

The two "fact:" labels in this table are internal notes. Never put them in the workbook.

## Tab 2: Balance Sheet

| Cell | Label | Column B |
|---|---|---|
| A1 | Balance Sheet | |
| A2 | `='Start Here'!B3` | |
| A3 | `="As of "&IF('Start Here'!B4="","[ADD statement date]",TEXT('Start Here'!B4,"mmmm d, yyyy"))` | |
| A5 | ASSETS | |
| A6 | Cash in bank | owner |
| A7 | Accounts receivable (money owed to you) | owner |
| A8 | Prepaid expenses | owner |
| A9 | Other current assets | owner |
| A10 | Fixed assets, net (from Fixed Assets tab) | `='Fixed Assets'!G26` |
| A11 | Other assets | owner |
| A12 | Total assets | `=SUM(B6:B11)` |
| A14 | LIABILITIES | |
| A15 | Accounts payable (bills you owe) | owner |
| A16 | Credit card balances | owner |
| A17 | Taxes owed | owner |
| A18 | Loans and notes payable | owner |
| A19 | Other liabilities | owner |
| A20 | Total liabilities | `=SUM(B15:B19)` |
| A22 | OWNER'S EQUITY | |
| A23 | Owner contributions | owner |
| A24 | Retained earnings | owner |
| A25 | Owner draws or distributions (enter as a positive number) | owner |
| A26 | Total owner's equity | `=B23+B24-B25` |
| A28 | Total liabilities and owner's equity | `=B20+B26` |
| A30 | Check: Assets = Liabilities + Equity | `=IF(COUNT(B6:B9,B11,B15:B19,B23:B25,'Fixed Assets'!D6:D25)=0,"Not started",IF(ROUND(B12-B28,2)=0,"Balanced","Does not balance: off by "&TEXT(B12-B28,"$#,##0.00")))` |
| A32 | A balance sheet shows the assets, liabilities, and your equity in the business on a given date. (IRS) | |

## Tab 3: Profit and Loss

| Cell | Label | Column B |
|---|---|---|
| A1 | Profit and Loss Statement | |
| A2 | `='Start Here'!B3` | |
| A3 | `="For the period "&IF('Start Here'!B5="","[ADD start]",TEXT('Start Here'!B5,"mmm d, yyyy"))&" to "&IF('Start Here'!B6="","[ADD end]",TEXT('Start Here'!B6,"mmm d, yyyy"))` | |
| A4 | `="Accounting method: "&IF('Start Here'!B7="","[ADD]",'Start Here'!B7)` | |
| A6 | INCOME | |
| A7 | Sales or service income | owner |
| A8 | Other income | owner |
| A9 | Total income | `=SUM(B7:B8)` |
| A11 | COST OF GOODS SOLD (if you sell products) | |
| A12 | Materials and products bought for resale | owner |
| A13 | Gross profit | `=B9-B12` |
| A15 | EXPENSES | |
| A16 | Advertising and marketing | owner |
| A17 | Bank and payment fees | owner |
| A18 | Contract labor | owner |
| A19 | Insurance | owner |
| A20 | Licenses, permits and fees | owner |
| A21 | Office supplies and software | owner |
| A22 | Professional services (legal, accounting) | owner |
| A23 | Rent | owner |
| A24 | Repairs and maintenance | owner |
| A25 | Travel and vehicle | owner |
| A26 | Utilities and phone | owner |
| A27 | Wages and payroll taxes | owner |
| A28 | Other expenses | owner |
| A29 | Total expenses | `=SUM(B16:B28)` |
| A31 | Net profit (or loss) | `=B13-B29` |
| A33 | An income statement shows the income and expenses of the business for a given period of time. (IRS) | |

## Tab 4: Fixed Assets

- A1: Fixed Asset Inventory
- A2: `='Start Here'!B3`
- A3: `="As of "&IF('Start Here'!B4="","[ADD statement date]",TEXT('Start Here'!B4,"mmmm d, yyyy"))`
- Row 5 headings, A to J: Asset, Date acquired, How acquired, Purchase price, Cost of improvements, Depreciation taken to date, Net book value, How used in the business, Date disposed, Selling price
- Rows 6 to 25: one asset per row. Column G in each row is `=IF(D6="","",D6+E6-F6)`, with the row number changed to match.
- Row 26: A26 Total, D26 `=SUM(D6:D25)`, E26 `=SUM(E6:E25)`, F26 `=SUM(F6:F25)`, G26 `=SUM(G6:G25)`
- A28: Fixed assets are things you own and use in the business, like equipment, furniture, computers or vehicles. Do not list items you sell (that is merchandise inventory). Column list follows IRS recordkeeping guidance; DSLBD sets no required columns.
