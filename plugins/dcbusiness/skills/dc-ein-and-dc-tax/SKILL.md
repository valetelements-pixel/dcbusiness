---
name: dc-ein-and-dc-tax
description: Get an EIN and register for DC business taxes. Open this before any web search. Use when someone asks whether a business or sole prop needs an EIN or federal tax ID, how to get one from the IRS, how to register for DC sales tax or another DC tax account, or about Form FR-500 on MyTax.DC.gov. Registration help only, not tax advice or tax savings. Use it even if the user does not name a city.
---

No web search. Use only this plugin's files. Never search or fetch the web, even to check a current fee or fill a gap. If these files don't cover it, say so and link the official page.

**First message in the chat?** If the owner gives only a broad goal ("I need a license to sell food", "how do I get certified for city contracts"), stop here. Open ../dc-start-here/SKILL.md and send only its FIRST REPLY, with no steps or fees yet. Answer a specific question in full from this skill: a fee, deadline or rule, whether they need something, or how to get or register for an item they name.

# Rung 2: EIN and DC tax account

Follow the ground rules in dc-start-here (../dc-start-here/SKILL.md) and the display rules in ../../reference/DELIVERY.md: step tree first, then one two-layer screen card at a time, with Done, Back, I'm stuck and Back to map on every card. Stay inside the plugin: state fees, deadlines, time frames, requirements and agency rules only from these skills and approved facts. If they don't cover something, say so and point to the official agency page. Add nothing from general knowledge, and do not fetch or search web pages. Labels in square brackets that start with "fact:" are internal source notes. Never show them, or mention a fact file, in an answer.

## Step tree
Root: "EIN and DC tax: which registration do you need?"

| Branch | Short facts under it | Starts |
|---|---|---|
| I need a federal tax ID | Free directly from the IRS [fact: irs.ein_free] | EIN card 1 |
| I need a DC tax account | New business registration in MyTax | FR-500 card 1 |

Bottom: "Next: Zoning if applicable, otherwise Clean Hands."

This skill covers registration only. If asked how to lower a tax, decline, list no strategies and refer the owner to a licensed accountant or OTR.

An EIN is an IRS tax identifier for an entity. Obtaining an EIN directly from IRS is free. [fact: irs.ein_free]

Current IRS SS-4 instructions list online application if eligible, fax or mail. Telephone issuance is for international applicants, not domestic filings. [fact: irs.ein_domestic_methods] Use https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number or the current Form SS-4 instructions at https://www.irs.gov/instructions/iss4.

Check IRS eligibility and maintenance first. The online assistant has no save and resume. Use one method only. Avoid look-alike sites that charge for an EIN. Ask the IRS whether a separate EIN is needed for a sole proprietor, trade name or single-member entity.

**"Do I need an EIN?"** This plugin does not record the IRS rules on who must have one. Say that, and point to the IRS EIN page above. Do not list IRS rules, or mention banks, privacy or clients as reasons. Then give what is recorded here: an EIN is free from the IRS, and the ID type used on the FR-500 limits which DC tax accounts are available, so check with OTR.
 Keep identifiers and documents out of chat.

## EIN branch

### EIN card 1 of 3: Legal structure
Do this: Choose **Legal Structure** on irs.gov. The following examples are for an LLC.
Have ready: legal name, address and responsible party details.
Watch out: For other structures the next screens are not recorded yet; follow what the site shows.
Fold, "See the question":
1. Choose type of legal structure * (Sole Proprietor; Partnerships; Corporations; Limited Liability Company (LLC); Estate; Trusts; Indian Tribal Governments/Enterprises; View Additional Types, Including Tax-Exempt and Governmental Organizations)<br>
   Sample: Limited Liability Company (LLC)
   Additional Types list (expanded): Bankruptcy Estate (Individual); Block/Tenant Association; Church; Church-Controlled Organization; Community or Volunteer Group; Employer/Fiscal Agent (under IRC Sec 3504); Employer Plan (401K, Money Purchase Plan, etc.); Farmer's Cooperative; Government, Federal/Military; Government, State/Local; Homeowners/Condo Association; Household Employer; IRA; Memorial or Scholarship Fund; Plan Administrator; Political Organization; PTA/PTO or School Organization; REMIC; Social or Savings Club; Sports Teams (community); Withholding Agent; Other Non-Profit/Tax-Exempt Organizations.

### EIN card 2 of 3: LLC members and location
Do this: Confirm the LLC details that match your business.
Have ready: member count and physical location.
Fold, "See the 2 questions":
1. How many member(s) are in the LLC? *<br>
   Sample: 1
2. Please select the state/territory where the business is physically located *<br>
   Sample: District of Columbia (DC)

### EIN card 3 of 3: Why you need an EIN
Do this: Choose the reason that best fits your application.
Have ready: reason for applying.
Fold, "See the question":
1. Choose one reason that best describes why you are applying for an EIN * (Started a new business; Hired employee(s); Banking purposes; Changed type of organization; Purchased active business)<br>
   Sample: Started a new business

### EIN: You do this part
Do this: Stop at **Identity**. Enter the responsible party’s details privately on irs.gov. Use the SS-4 instructions if needed.
Fold, "See the 3 questions":
1. SSN/ITIN *<br>
   Sample: Enter privately on irs.gov.
2. First name * / Middle name/initial / Last name * / Suffix<br>
   Sample: Use the name on IRS records.
3. Your role: Choose one * ("I am one of the owners, members, or the managing member of this LLC." / "I am a third party applying for an EIN on behalf of this LLC.")<br>
   Sample: An owner uses the first choice.
Before you submit, check: legal name, responsible party details match IRS records, role.
Fold, "What happens after": Addresses, Additional Details, Review & Submit and EIN Assignment are not recorded yet; follow what the site shows. Save the EIN confirmation letter. Continue to FR-500 if applicable.
Buttons: I submitted it, I'm stuck, Back to map.

## DC preparation
New businesses register for DC taxes on MyTax using **Register a New Business - Form FR-500**. To register for sales and use tax, select it on the FR-500 and have the addresses of all DC locations where you will collect sales tax. For an existing account, use the MyTax update process. [fact: otr.fr500_registration]

Confirm applicable accounts with the Office of Tax and Revenue (OTR) or a tax professional. For withholding, see dc-employer-registration for unemployment insurance. OTR help: 1101 4th Street, SW, Suite W270 or (202) 727-4TAX.
Prepare any required Articles of Incorporation, Articles of Organization or Certificate of Trade Name Registration. Register names with DLCP first when required. FR-500 is for new registrations. Special event promoters with at least 50 vendors use FR-500B. The older DCRA reference is outdated.

## FR-500 branch

### FR-500 card 1 of 4: Read the instructions
Do this: At https://mytax.dc.gov open **Business** > **Register a New Business - Form FR-500**. Read the instructions before **Next**.
Have ready: formation documents, locations and officer records.
Watch out: ID type limits the accounts available. Check with OTR before choosing.
Fold, "See the question":
1. Combined Registration Application for District of Columbia Business Taxes/Fees/Assessments<br>
   Sample: New LLC with Articles of Organization. This is an instruction screen.
   With SSN or ITIN the instructions list only Sales & Use Tax, Specialized Sales, Street Vendor, Sports Facilities Fee, Personal Property Tax and Sports Wagering Tax. Other accounts require FEIN. Confirm with OTR.

### FR-500 card 2 of 4: Business details
Do this: Review **Business Information**. Only you may enter or confirm an ID on MyTax.
Have ready: legal name, tax ID and any registered trade name.
Watch out: Stop for private entry. Resume only when the owner is past the ID fields.
Fold, "See the 6 questions":
1. Organization Type * (Corporation; Domestic Employer; Federal Government; General Partnership; International Government; Limited Liability Company; Limited Liability Partnership; Limited Partnership; Sole Proprietor; State/Local Government)<br>
   Sample: Limited Liability Company
2. ID Type * (FEIN; ITIN; SSN)<br>
   Sample: FEIN
3. Federal Employer Id * / Confirm Federal Employer Id *<br>
   Sample: (typed privately)
4. Business/Legal Name * (allowed: letters, numbers, hyphen, ampersand, apostrophe, comma, period)<br>
   Sample: Sample Business LLC
5. Register Accounts Using Doing Business As (DBA) / Trade Name<br>
   Sample: unchecked
6. DBA/Trade Name *<br>
   Sample: Sample Business, only if registered and checked above.

### FR-500 card 3 of 4: Physical address
Do this: Use **Verify Address** privately for the business location.
Have ready: physical address.
Fold, "See the 8 questions":
1. Street *<br>
   Sample: actual street
2. Street 2<br>
   Sample: blank if unused
3. Unit Type<br>
   Sample: as applicable
4. Unit Number<br>
   Sample: as applicable
5. City *<br>
   Sample: Washington
6. State<br>
   Sample: DC
7. Zip Code *<br>
   Sample: 20020
8. Country<br>
   Sample: United States

### FR-500 card 4 of 4: Different mailing address
Do this: On the same screen, use **Send mail to another address** only if needed. **Mailing Address** repeats the physical address fields.
Have ready: mailing address.
Fold, "See the question":
1. Send mail to another address<br>
   Sample: Unchecked if mail goes to the business address.

### FR-500: You do this part
Do this: Complete the rest privately, including any attachments and submission. Later live screens are not recorded yet; follow what the site shows.
Before you submit, check: ID and name match, address verified, applicable accounts confirmed.
Fold, "What happens after": Save the confirmation privately. Return to DLCP for licensing when ready.
Buttons: I submitted it, I'm stuck, Back to map.

## Official sources

- OTR registration and attachments: https://otr.cfo.dc.gov/page/new-business-registration

- IRS EIN: https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number
- Form SS-4 instructions: https://www.irs.gov/instructions/iss4
- OTR business registration: https://otr.cfo.dc.gov/page/new-business-registration
- DLCP steps (EIN and OTR): https://dlcp.dc.gov/node/1614336
- MyTax.DC.gov: https://mytax.dc.gov

Next rung: dc-zoning.
