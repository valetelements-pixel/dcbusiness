---
name: dc-zoning
description: Zoning approval for a Washington, DC business address. Open this before any web search. Use when someone runs a business from a home or apartment, rents and needs landlord consent, or is opening a shop or office, and asks about a permit, a Home Occupation Permit (HOP, eHOP) or a Certificate of Occupancy (C of O), including cost and timing. Shows a step tree, then one screen card at a time.
---

No web search. Use only this plugin's files. Never search or fetch the web, even to check a current fee or fill a gap. If these files don't cover it, say so and link the official page.

**First message in the chat?** If the owner gives only a broad goal ("I need a license to sell food", "how do I get certified for city contracts"), stop here. Open ../dc-start-here/SKILL.md and send only its FIRST REPLY, with no steps or fees yet. Answer a specific question in full from this skill: a fee, deadline or rule, whether they need something, or how to get or register for an item they name.

# Rung 3: Zoning

Follow the ground rules in dc-start-here (../dc-start-here/SKILL.md) and the display rules in ../../reference/DELIVERY.md: step tree first, then one two-layer screen card at a time, with Done, Back, I'm stuck and Back to map on every card. Stay inside the plugin: state fees, deadlines, time frames, requirements and agency rules only from these skills and approved facts. If they don't cover something, say so and point to the official agency page. Add nothing from general knowledge, and do not fetch or search web pages. Labels in square brackets that start with "fact:" are internal source notes. Never show them, or mention a fact file, in an answer.

## What this rung is
Before the business license, DC checks that the business is allowed at its address. DLCP says to skip this rung if the business address is outside DC. If the situation is unusual (a use that may not be allowed on that block), say the Department of Buildings (DOB) decides and point to DOB or DLCP's Business Resource Center. Do not decide for the owner.

## Step tree
Root: "Zoning: where do you work?"
| Branch | Short facts under it | Starts |
|---|---|---|
| DC home I own | Try eHOP in BOSS; else HOP from DOB; \$36.30 + \$36.30 [fact: dob.hop_fees] | HOP cards, owner |
| DC home I rent | Owner consent letter; ID with this address; or a utility bill from the last 60 days [fact: dob.hop_renter_bill] | HOP cards, tenant |
| Office or shop in DC | Certificate of Occupancy; lease or deed ready; \$82.50 for a small space [fact: dob.coo_small_fee] | CofO cards |
| Outside DC | Skip this step | Mark Zoning "Not needed"; show map |
Bottom: "Next: Clean Hands."

eHOP note: DLCP describes an expedited HOP inside BOSS for eligible businesses, but the captured BOSS license screens did not show it. Say "you may be offered eHOP while applying for your license; if you see it, you can use it." Never promise it.

---

## HOP branch: DOB Citizen Access > Building > Home Occupation Permit
Site tabs: 1 HOP Type, 2 Business Information, 3 Location and Contacts, 4 Documents and Notices, 5 Review. Every screen has "Save and resume later" and "Continue Application »". Tell the owner to use Continue Application.

### HOP card 1 of 4: HOP type
Do this: Open DOB's Home Occupation Permit page (https://dob.dc.gov/node/1616176), start an application, and tick the **one** option that sounds most like your business. Tap **Continue Application »**.
Have ready: one plain sentence about what you do.
Fold, "See the 9 choices": 
- I do office work from home that doesn't need a license, like consulting or computer work
- I am a doctor, dentist, barber, accountant, architect, or other licensed professional
- I run a daycare (child development home) out of my home
- I cook food in my home that I sell somewhere else
- I rent out rooms in my home to guests overnight
- I teach or tutor students of any age in my home
- I take photos, create art, or make and tailor clothes in my home
- My business operates out of a commercial property, not a home (go to the CofO branch instead)
- None of HOPs Listed (call DOB before applying)

### HOP card 2 of 4: Business details
Do this: Describe your business, give the trade name for the permit, count employees, and set your days and hours. Tap **Continue Application »**.
Have ready: trade name; number of employees including you; your working days and hours.
Fold, "See the 10 questions" (sample answer under each):
1. Please describe your business in your own words. (Remote consulting and computer-based office work; no customer visits.)
2. What Trade Name should be shown on the Home Occupation Permit? (Sample Business LLC)
3. How many employees does the business have, including you? (1)
4. How many of the business's employees live outside of the home where the business is based? (0)
5. How is the business structured? Corporation, Licensed Professional, Limited Liability Company, Limited Partnership, Partnership, Sole Proprietorship (exact list to confirm). (Limited Liability Company)
6. How are you related to the owner named in this application? (I am the named applicant; exact wording to confirm)
7. Please enter your professional license number. Optional. (blank)
8. Will there be visitors to the property during these hours? (No)
9. Operation days, Monday to Sunday. (Monday to Friday)
10. Start Time, AM/PM, End Time, AM/PM. (09:00 AM to 05:00 PM)

### HOP card 3 of 4: Property details
Do this (owner): Say you own the home, then answer the property questions. Tap **Continue Application »**.
Do this (tenant): Say you rent, then answer the property questions. Watch out: DOB's red notice says tenants must upload a Property Owner Consent Letter and a driver's license or state ID, and, if the ID address differs, a residential utility bill from the last 60 days before applying; the ID or bill must show this address. [fact: dob.hop_renter_bill] Do not say which document takes longest to get; no time is recorded here.
Have ready: type of home and its total square feet; square feet used for the business.
Fold, "See the 8 questions":
1. Does the business owner own the home where this business is based, or do they rent space in it? (owner or tenant; exact choice labels to confirm)
2. What type of home is this property? (single-family home, two-family home, unit in a condo or apartment building; exact wording to confirm)
3. What is the total square footage of the housing unit where this business will be located? (1,200)
4. Are there any other home-based businesses in this unit? (No)
5. Is there another medical or dental practice on site? Optional. (No)
6. How many square feet will be used for this business? (100)
7. Will the property need architectural or structural changes for this business to operate? (No; Yes asks for a permit number)
8. Is this property involved in a Board of Zoning Adjustment (BZA) case? (No; Yes asks for the case number)
Owners may see one or two extra questions about other active home permits (not recorded yet).

### HOP card 4 of 4: Location and contacts
Do this: Type only your **Street No.** and **Street Name**, tap **Search & Validate**, and pick your address. Then fill in the owner's name and mailing address.
Have ready: home address; owner's name, mailing address and cell phone.
Watch out: the search fills in Square, Suffix and Lot. If it doesn't, look them up by address on DC's SCOUT site.
Fold, "See the questions":
- Address: Street No., St Fraction, Street Name, Street Type, Unit No., City, State, Quadrant, Zip. Type only number and name, then Search & Validate.
- Parcel: Square Suffix Lot (filled by the search).
- Owner: Owner Name, Address Line 1, City, State, Zip, Country, Cell Phone.

### HOP: You do this part
Do this: Continue to **Documents and Notices**, then **Review**. Upload what DOB asks for, check every answer, then submit and pay yourself.
Fees: filing \$36.30 and issuance \$36.30, from DOB's fee schedule; pay what DOB's screen shows. [fact: dob.hop_fees]
Before you submit, check: trade name matches your registration; days, hours and square feet are right; address was picked from the search.
Fold, "What happens after": save the confirmation or record number DOB shows; keep the permit for your business license. These last screens are not recorded yet; follow what DOB shows, and tap I'm stuck with a screenshot if unclear.

- DOB says review typically takes 24 hours for non-childcare applications. DOB publishes no time for food or lodging HOPs. [fact: dob.hop_review_time]
- For childcare, DOB gives 72 hours to schedule the inspection. DOB publishes no total time to permit issuance. [fact: dob.hop_childcare_inspection_scheduling]

Buttons: I submitted it, I'm stuck, Back to map.

---

## CofO branch: DOB Certifi
Certifi stages: Property Address, Applicant Validation, Existing CofO, Building Description, Permits, Summary and Submission.

### CofO card 1: Property address
Do this: In Certifi tap **+ Add new application**, then enter the property's street number, street name, street type, unit and quadrant, and search.
Have ready: lease or deed; the exact address.
Watch out (DOB's tip): for numbered streets include "th", "rd" or "st" (4th Street SW), and spell out North, South, East or West (North Capitol).
Fold, "See the questions": Street Number; Street Number Suffix (if applicable), default Non-applicable; Street Name ("Please use the full street name."); Street Type; Unit number (if applicable); Quadrant; a checkbox for an address not yet registered (exact wording to confirm); Search.

### CofO: You do this part
The later Certifi stages are not recorded yet. Follow what Certifi shows. For 5,000 square feet or less, DOB's schedule works out to about \$82.50; pay what the screen shows. [fact: dob.coo_small_fee]
Buttons: I submitted it, I'm stuck, Back to map.

---

## Official sources
- DLCP steps (zoning): https://dlcp.dc.gov/node/1614336
- DOB Home Occupation Permit: https://dob.dc.gov/node/1616176
- DOB HOP review and inspection scheduling: https://dob.dc.gov/service/get-home-occupation-permit-1
- DOB Certificate of Occupancy: https://dob.dc.gov/service/get-certificate-occupancy
- DOB fee schedule: https://dob.dc.gov/page/building-permit-fee-schedule-0

Next rung: dc-clean-hands.
