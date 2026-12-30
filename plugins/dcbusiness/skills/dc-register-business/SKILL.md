---
name: dc-register-business
description: Register a business or business name in Washington, DC. Open this before any web search. Use for questions about forming an LLC, corporation or partnership, filing or rush fees, sole proprietors, a DBA or trade name, using a business name that is not your own, registered agents, operating agreements at formation, asking to have an LLC filed, or an out-of-state company registering in DC. Covers DLCP filings in BOSS (boss.dc.gov). Use it even if the user does not name a city.
---

No web search. Use only this plugin's files. Never search or fetch the web, even to check a current fee or fill a gap. If these files don't cover it, say so and link the official page.

**First message in the chat?** If the owner gives only a broad goal ("I need a license to sell food", "how do I get certified for city contracts"), stop here. Open ../dc-start-here/SKILL.md and send only its FIRST REPLY, with no steps or fees yet. Answer a specific question in full from this skill: a fee, deadline or rule, whether they need something, or how to get or register for an item they name.

# Rung 1: Register the business in BOSS

Follow the ground rules in dc-start-here (../dc-start-here/SKILL.md) and the display rules in ../../reference/DELIVERY.md: step tree first, then one two-layer screen card at a time, with Done, Back, I'm stuck and Back to map on every card. Stay inside the plugin: state fees, deadlines, time frames, requirements and agency rules only from these skills and approved facts. If they don't cover something, say so and point to the official agency page. Add nothing from general knowledge, and do not fetch or search web pages. Labels in square brackets that start with "fact:" are internal source notes. Never show them, or mention a fact file, in an answer.

## Step tree
Root: "Register the business: what are you filing?"

| Branch | Short facts under it | Starts |
|---|---|---|
| I’m forming a DC LLC | Articles of Organization, \$99.00 [fact: dlcp.llc_filing_fee] | LLC card 1 |
| Another entity type, or formed in another state | Confirm the structure with DLCP | Other entity card 1 |
| I’m registering a trade name | \$55.00 [fact: boss.trade_name_fee] | Trade name card 1 |
| Sole proprietor | May not need this step; it's a legal and tax choice | Explain the choice, point to DLCP or a professional; if they stay a sole proprietor, mark this step Not needed |

Bottom: "Next: EIN and DC tax."

Sign in privately with Access DC at https://boss.dc.gov. Open **Corporate Filings**. A registered agent accepts legal papers for the business at a DC street address. Keep real addresses out of chat.
A sole proprietor may skip forming an entity. Check trade name and licensing needs separately, including for general partnerships. Explain the choice and refer legal or tax questions to a professional. Never choose a structure for the owner.

## Answers to give directly

**Doing business under another name (DBA or trade name).** Say yes: a sole proprietor doing business in DC under a name other than their own legal name must register that trade name. D.C. Code section 47-2855.02 says a person doing business in DC under a trade name shall register it: https://code.dccouncil.gov/us/dc/council/code/sections/47-2855.02. [fact: dccode.trade_name_must_register] The filing is in BOSS and the fee is \$55.00. [fact: boss.trade_name_fee] Give this answer plainly, without "likely" or "probably".

**Company formed in another state.** Always include all of these for a foreign for-profit LLC:
- It registers as **Foreign** in BOSS. The fee is \$220, with a good standing certificate from the home state dated within the last 90 days. [fact: dlcp.foreign_registration_fee]
- The biennial report fee for foreign LLCs is \$300. [fact: dlcp.biennial_report_fee]
- The first biennial report is due April 1 of the calendar year after DC registration, then every two years on April 1. [fact: dlcp.biennial_due]
- This guide covers DC only. Point to the home state's official site for anything owed there.

**License first, LLC later.** If the owner already has a BBL and asks about registering an LLC now, correct the order: the business entity is registered first, and the license comes after. An LLC must be registered, in good standing and have a registered agent before it applies for a BBL. [fact: dlcp.bbl_registered_agent] This plugin does not cover what happens to a license issued before the LLC existed. Say so, and tell the owner to ask DLCP at (202) 671-4500. Do not say the license stays valid, ends or transfers. Refer the choice to form an LLC to a licensed attorney or accountant, and do not describe what an LLC protects.

## LLC branch

### LLC card 1 of 10: New or existing business
Do this: Open **Create or Register Entity** > **Initial Filing** and choose **Domestic**.
Have ready: your Access DC login (you sign in yourself).
Fold, "See the question":
1. Which type of entity would you like to create? * (Domestic: "I want to create a new entity that doesn't exist yet, in any other state/country." / Foreign: "I have an out-of-state entity and looking to register to do business in the District of Columbia.")<br>
   Sample: Domestic

### LLC card 2 of 10: Legal structure
Do this: Choose the structure on **Legal Structure** and tap **Next**.
Have ready: your chosen legal form.
Fold, "See the question":
1. What type of entity would you like to create? * (Domestic Limited Liability Company; Domestic Business Corporation; Domestic Nonprofit Corporation; Domestic General Cooperative Association; Domestic Limited Cooperative Association; Domestic Limited Liability Partnership; Domestic Limited Partnership; Domestic Statutory Trust; Domestic Act of Congress Corporation)<br>
   Sample: Domestic Limited Liability Company

### LLC card 3 of 10: Check the name
Do this: Use **Check Availability** on **Entity Name** for the Articles of Organization.
Have ready: proposed name and backup.
Watch out: The result does not reserve the name. **Save and Continue** creates a draft you cannot delete.
Fold, "See the 4 questions":
1. Do you have a Name Reservation? (Yes / No)<br>
   Sample: No
2. Election Types (Professional Limited Liability Company; Series Limited Liability Company)<br>
   Sample: Leave both unchecked
3. Entity Name *<br>
   Sample: Sample Business LLC
4. Suffix (Note: Entity name must end with suffix) (Limited Liability Company; Limited Company; L.L.C.; LLC)<br>
   Sample: LLC

### LLC card 4 of 10: Business details
Do this: Complete **Entity Information**. A future date opens **Select Effective Date**.
Have ready: contact details, start date and purpose.
Watch out: Online dates run from 5 to 90 days from today. Paper DLC-1 instructions differ. [fact: boss.future_effective_date_window]
Fold, "See the 5 questions":
1. Same as Submitter Email?<br>
   Sample: unchecked
2. Entity Email *<br>
   Sample: owner@samplebusiness.com
3. Entity Phone *<br>
   Sample: 202-555-0100
4. Effective Date (Soonest possible date; Future effective date (**5-90** days from today) [fact: boss.future_effective_date_window])<br>
   Sample: Soonest possible date
5. Purpose *<br>
   Sample: To engage in any lawful business activity permitted for a limited liability company in the District of Columbia.

### LLC card 5 of 10: Principal office
Do this: Complete **Principal Office (Street Address)** and check **Principal Office ( Mailing Address )**.
Have ready: real street and mailing addresses.
Watch out: If validation fails, match the postal spelling. Uncheck the box for a different mailing address.
Fold, "See the 7 questions":
1. Country * (dropdown options not recorded yet)<br>
   Sample: United States
2. Zip Code *<br>
   Sample: 20020
3. Street Address 1 *<br>
   Sample: your real DC street address
4. Suite/Apt/Unit<br>
   Sample: blank
5. City *<br>
   Sample: Washington
6. State *<br>
   Sample: District of Columbia
7. Same as Principal Office (Street Address)<br>
   Sample: checked

### LLC card 6 of 10: Who accepts legal papers?
Do this: In **Registered Agent Information**, use **Search** for an existing agent or enter the agreed agent under **Create New**.
Have ready: agent consent, contact details and DC address.
Watch out: Only use **Save Registered Agent** for a real, consenting agent. If a phone is missing, check **Edit**.
Fold, "See the 8 questions":
1. Select Existing Registered Agent / Create New<br>
   Sample: Select Existing Registered Agent
2. Search by Name<br>
   Sample: name of a commercial agent or the person you've arranged
3. Registered Agent Type * (Individual / Entity)<br>
   Sample: Individual
4. First Name * / Last Name *<br>
   Sample: Jordan / Sample
5. Middle Name / Suffix<br>
   Sample: blank
6. Entity Name *<br>
   Sample: the registered agent company's name (Entity only, use **Search Entity**)
7. Email * / Phone *<br>
   Sample: owner@samplebusiness.com / 202-555-0100
8. Street Address: Country * / Zip Code * / Street Address 1 * / Suite/Apt/Unit / City * / State *<br>
   Sample: United States, 20020, actual DC street, Washington, DISTRICT OF COLUMBIA

### LLC card 7 of 10: Who owns or controls the business?
Do this: Use **+ Add Beneficial Owner** for each owner BOSS requires. For **Individual**, use the details below and **Save Beneficial Owner**.
Have ready: ownership and control records, business and home addresses.
Watch out: Include people over 10% and those who control decisions or daily operations even at or below that share.
Fold, "See the 7 questions":
1. Select Type * (Individual / Entity)<br>
   Sample: Individual
2. First Name * / Last Name *<br>
   Sample: Jordan / Sample
3. Middle Name / Suffix<br>
   Sample: blank
4. Beneficial Owner's Email *<br>
   Sample: owner@samplebusiness.com
5. Phone<br>
   Sample: 202-555-0100
6. Entity Address: Country * / Zip Code * / Street Address 1 * / Suite/Apt/Unit / City * / State *<br>
   Sample: business address
7. Primary Residence: same address fields<br>
   Sample: owner's home address

### LLC card 8 of 10: Company owner, if applicable
Do this: For **Entity**, complete the company record and use **Save Beneficial Owner**. Skip this part for individuals.
Have ready: company name, contact and addresses.
Fold, "See the 6 questions":
1. Search Entity Name (+ Search Entity)<br>
   Sample: the owning company's name
2. Entity Name *<br>
   Sample: the owning company's legal name
3. Beneficial Owner's Email *<br>
   Sample: owner@samplebusiness.com
4. Phone<br>
   Sample: 202-555-0100
5. Street Address (Country *, Zip Code *, Street Address 1 *, Suite/Apt/Unit, City *, State *)<br>
   Sample: actual business address
6. Mailing Address (Same as Street Address checkbox, then optional address fields)<br>
   Sample: Same as Street Address

### LLC card 9 of 10: Who files the articles?
Do this: Use **+ Add Organizer** for the person or entity authorized to file, then **Save Organizer**.
Have ready: organizer name and address.
Watch out: The organizer cannot be changed after registration.
Fold, "See the 6 questions":
1. Select Type * (Individual / Entity)<br>
   Sample: Individual
2. First Name * / Last Name *<br>
   Sample: Jordan / Sample
3. Middle Name / Suffix<br>
   Sample: blank
4. Search Entity Name (+ Search Entity), Entity Name *<br>
   Sample: the filing company's legal name (Entity only)
5. Address: Country * / Zip Code * / Street Address 1 * / Suite/Apt/Unit / City * / State *<br>
   Sample: your address
6. Mailing Address: Same as Address (checkbox), then optional Country / Zip Code / Street Address 1 / Suite/Apt/Unit / City / State<br>
   Sample: Same as Address checked

### LLC card 10 of 10: Optional terms
Do this: Review **Miscellaneous Provisions** privately before **Save and Continue**.
Have ready: any attorney-approved provisions or PDFs.
Watch out: Only you upload files. **Custom Articles** replaces the standard articles. Ask an attorney if unsure.
Fold, "See the 3 questions":
1. Upload box (Note: Only PDF files are allowed, with each file up to 20 MB.)<br>
   Sample: none
2. Miscellaneous Provisions<br>
   Sample: blank
3. Custom Articles<br>
   Sample: unchecked

### LLC: You do this part
Do this: At **Review & Sign**, review each section with **Edit** if needed. Only you may attest, sign, use **+ Add** for another signer, use **Preview** or **Add to Cart**, and pay.
Fold, "See the 5 questions":
1. I have read and understand the District's Periodic Reporting Requirements. *<br>
   Sample: Check personally only after reading the reporting requirements.
2. By typing my name below, I am attesting to the truth and accuracy of the information provided. ...<br>
   Sample: Read the full warning privately. Check only if true.
3. Signature *<br>
   Sample: your full name
4. Title or Capacity *<br>
   Sample: Organizer
5. Choose your filing timeline:<br>
   Sample: Standard
Fees: DLCP lists \$99.00 for domestic LLC articles. Pay what the screen shows. [fact: dlcp.llc_filing_fee]
Before you submit, check: name and suffix, agent and owners, signer authority.
Fold, "What happens after": Payment and confirmation screens are not recorded yet; follow what the site shows. Save the approval and file number privately. See dc-biennial-report for the April 1 deadline and later reports every two years. [fact: dlcp.biennial_due]
Buttons: I submitted it, I'm stuck, Back to map.

## Other entity branch

### Other entity card 1 of 2: New or existing business
Do this: Open **Create or Register Entity** > **Initial Filing** and choose the matching **Entity Type**.
Have ready: where the business was formed.
Fold, "See the question":
1. Which type of entity would you like to create? * (Domestic: "I want to create a new entity that doesn't exist yet, in any other state/country." / Foreign: "I have an out-of-state entity and looking to register to do business in the District of Columbia.")<br>
   Sample: Domestic

### Other entity card 2 of 2: Legal structure (Domestic only)
Do this: For Foreign, skip this card. For Domestic, choose the structure on **Legal Structure** and tap **Next**.
Have ready: your chosen legal form.
Fold, "See the question":
1. What type of entity would you like to create? * (Domestic Limited Liability Company; Domestic Business Corporation; Domestic Nonprofit Corporation; Domestic General Cooperative Association; Domestic Limited Cooperative Association; Domestic Limited Liability Partnership; Domestic Limited Partnership; Domestic Statutory Trust; Domestic Act of Congress Corporation)<br>
   Sample: Domestic Limited Liability Company

### Other entity: You do this part
For a foreign for-profit LLC, the registration fee is \$220. Upload a good standing certificate from your home state or jurisdiction of formation dated within the last 90 days. [fact: dlcp.foreign_registration_fee]
Do this: Later screens for Foreign and other structures are not recorded yet; follow what the site shows. Review, sign and pay privately.
Before you submit, check: formation jurisdiction, legal structure, current DLCP fee.
Fold, "What happens after": Payment and confirmation screens are not recorded yet; follow what the site shows. Save the approval and file number privately.
Buttons: I submitted it, I'm stuck, Back to map.

## Trade name branch

### Trade name card 1 of 6: Who uses the name?
Do this: Under **Trade Name**, use **File Now** for **Trade Name Registration**. Choose **Type of Trade Name**.
Have ready: business structure and registration status.
Watch out: Wait for entity approval before adding a trade name to it.
Fold, "See the question":
1. Type of Trade Name ("I want to add a trade name (or a Doing Business As) name to an entity I have already registered (LLC, Corporation etc.)" / "I operate as a sole proprietor, general partnership or other unincorporated entity and want to register a trade name to operate under.")<br>
   Sample: Second choice (sole proprietor example)

### Trade name card 2 of 6: Owner details
Do this: Complete **Trade Name Owner** for a sole proprietor. The registered-entity version is not recorded yet; follow what the site shows.
Have ready: contact details and validated addresses.
Fold, "See the 5 questions":
1. Non Filing Entity type * (Sole-proprietor; General partnerships; Unincorporated nonprofit associations (UNA); Unincorporated condominium associations (UCA); Other)<br>
   Sample: Sole-proprietor
2. Sole-proprietor Information: First Name * / Last Name * / Middle Name / Suffix<br>
   Sample: Jordan / Sample
3. Street Address: Country * / Zip Code * / Street Address 1 * / Suite/Apt/Unit / City * / State *<br>
   Sample: your address
4. Mailing Address: Same as Street Address (checkbox) + same fields<br>
   Sample: checked
5. Trade Name Email: Same as Submitter Email? (checkbox), Trade Name Email *<br>
   Sample: owner@samplebusiness.com

### Trade name card 3 of 6: Check the trade name
Do this: Use **Check Availability** for **Trade Name**.
Have ready: a trade name without entity qualifiers such as LLC, Corp or LP. DLCP allows the word "company". [fact: dlcp.trade_name_no_entity_qualifier]
Watch out: DLCP makes the final decision. This search does not reserve the name.
Fold, "See the question":
1. Trade Name *<br>
   Sample: Sample Business

### Trade name card 4 of 6: Where the business operates
Do this: Complete **Trade Name Address** using **Principal Office (Street Address)**.
Have ready: office and trade name addresses.
Fold, "See the 7 questions":
1. Country * (dropdown options not recorded yet)<br>
   Sample: United States
2. Zip Code *<br>
   Sample: 20020
3. Street Address 1 *<br>
   Sample: your real DC street address
4. Suite/Apt/Unit<br>
   Sample: blank
5. City *<br>
   Sample: Washington
6. State *<br>
   Sample: District of Columbia
7. Same as Principal Office (Street Address)<br>
   Sample: checked

### Trade name card 5 of 6: Who accepts legal papers?
Do this: In **Registered Agent Information**, use **Search** for an existing agent or enter the agreed agent under **Create New**.
Have ready: agent consent, contact details and DC address.
Watch out: Only use **Save Registered Agent** for a real, consenting agent. If a phone is missing, check **Edit**.
Fold, "See the 8 questions":
1. Select Existing Registered Agent / Create New<br>
   Sample: Select Existing Registered Agent
2. Search by Name<br>
   Sample: name of a commercial agent or the person you've arranged
3. Registered Agent Type * (Individual / Entity)<br>
   Sample: Individual
4. First Name * / Last Name *<br>
   Sample: Jordan / Sample
5. Middle Name / Suffix<br>
   Sample: blank
6. Entity Name *<br>
   Sample: the registered agent company's name (Entity only, use **Search Entity**)
7. Email * / Phone *<br>
   Sample: owner@samplebusiness.com / 202-555-0100
8. Street Address: Country * / Zip Code * / Street Address 1 * / Suite/Apt/Unit / City * / State *<br>
   Sample: United States, 20020, actual DC street, Washington, DISTRICT OF COLUMBIA

### Trade name card 6 of 6: Optional files
Do this: Review **Upload**. Only you can upload any files privately.
Have ready: any supporting PDFs.
Watch out: Only PDF files are allowed, with each file up to 20 MB.
Fold, "See the question":
1. Drop files here or click to upload<br>
   Sample: No file in the example.

### Trade name: You do this part
Do this: At **Review & Sign**, check the owner. Review each section with **Edit** if needed. Only you may attest, sign, use **+ Add** for another signer, use **Preview** or **Add to Cart**, and pay.
Fold, "See the 4 questions":
1. By typing my name below, I am attesting to the truth and accuracy of the information provided. ...<br>
   Sample: Read the full warning privately. Check only if true.
2. Signature *<br>
   Sample: your full name
3. Title or Capacity *<br>
   Sample: Authorized Person
4. Choose your filing timeline:<br>
   Sample: Standard
Fees: BOSS shows \$55.00. Pay what the screen shows. [fact: boss.trade_name_fee]
Before you submit, check: trade name, owner, signing authority.
Fold, "What happens after": Payment and confirmation screens are not recorded yet; follow what the site shows. Save the approval and file number privately.
Buttons: I submitted it, I'm stuck, Back to map.

## Filing notes
Standard approval typically takes 5 business days. ACH/eCheck adds 5 days before review. [fact: boss.standard_approval_time]
At **Review & Sign**, rush service costs \$50 for 3-day service or \$100 for 1-day service (by the end of the next business day). Only credit card payments qualify for rush service. Check the price before paying. [fact: boss.expedite_fees]
DLCP LLC fees: https://dlcp.dc.gov/page/corporations-division-fees-limited-liability-company

## Official sources

- DLCP rush service and foreign registration FAQ: https://dlcp.dc.gov/page/corporations-division-business-registration-faqs
- Foreign entity fees: https://dlcp.dc.gov/page/corporations-division-fees-foreign-non-dc-entities
- Trade name rules: https://dlcp.dc.gov/service/trade-name

- BOSS: https://boss.dc.gov
- DLCP steps to a Basic Business License: https://dlcp.dc.gov/node/1614336
- Trade name fees: https://dlcp.dc.gov/page/corporations-division-fees-trade-name-filing

Next rung: dc-ein-and-dc-tax.
