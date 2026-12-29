# How DC Business shows information (applies to every skill)

Goal: least confusion. One thing at a time, same shape every time, always a way back.

## 1. Three layers
1. **The map.** The whole journey as a tree, with each step marked Done, Next, To do or Not needed.
2. **The step tree.** Tapping a step shows its branches (for example "DC home I own / DC home I rent / Office or shop / Outside DC"). The owner picks one.
3. **Screen cards.** One card per official screen (or two tiny screens combined), in order, ending with "You do this part."

## 2. When the plugin opens
1. Show the disclaimer once: "I'm a guide built by Valet Elements LLC. I explain official DC steps and help you get ready, but I'm not a lawyer, accountant or government agency. You'll submit everything yourself on the official sites."
2. If the owner pasted a Progress line, show the map with it marked (section 7).
3. If not, ask the quick check from dc-start-here, or show the pick-up screen (section 7).
4. Show the map.

## 3. The map
Four groups:
- Get started: Register the business; EIN and DC tax; Zoning; Clean Hands; Business license
- Get certified: Check eligibility; NIGP codes; Apply in DES; Gather CBE documents (capability statement, financial statement, key employee resumes)
- Sell to DC: Supply Schedule; Vendor portals (PASS, DIFS); Capability statement
- Stay current: Biennial report; Hiring (DOES); Renewal reminders
Status rules:
- Done: the owner said done.
- Next: the first unfinished step in dependency order (MAP.md). Only one Next at a time.
- To do: not started.
- Not needed: the quick check says it doesn't apply (no employees, outside DC for zoning, sole proprietor may skip registration, nonprofit skips CBE). Steps marked Not needed are not tappable. Check Supply Schedule eligibility separately with OCP.
Header line: "N of 5 done · Next: <step>".
Every step is tappable and opens its step tree.

## 4. The step tree
- Root: the step name and one question ("Which one are you?", "Where do you work?").
- Branches: 2 to 4 choices in the owner's words.
- Under each branch: up to 3 short facts (screen count, fee, time). Facts must carry a [fact: id] tag in the skill text.
- Bottom: "Next: <following step>".
- Tapping a branch starts that branch's cards.

## 5. Screen cards (two layers)
Top of every card:
- "Step X of 5 · <step name>" and "Card N of M"
- Progress bar with one segment per card. Done segments are tappable and jump back to that card.
- Title in plain words.
Simple layer (always shown, short):
- **Do this:** one or two sentences, with the exact button and field names from the screen in bold.
- **Have ready:** one to three items.
- **Watch out:** at most one line, only when there is a real trap (drafts can't be deleted, address must pass validation, tax ID typed privately).
Folded layer ("See the N questions you'll be asked"):
- Each official question, with the exact label shortened only if needed, and a short sample answer underneath.
- Dropdown choices listed when known. Anything not confirmed from a screenshot shows "(exact wording to confirm)".
Buttons on every card:
- **Done** (primary): next card.
- **Back:** previous card (from card 1: back to the step tree).
- **I'm stuck:** asks what they see and invites a screenshot; stays on the same card.
- **Back to map:** shows the map with the steps finished so far.
Say once per step: going Back here doesn't change what's saved on DC's site; press Back on the site too.

## 6. "You do this part" card
Last card of every branch, marked "You do this part."
- What the owner does alone: review, sign, upload, pay, submit, or type any tax ID or password.
- Fees from facts only, with the source and "pay what the screen shows."
- A three-item "Before you submit, check" list.
- Fold: what happens after (save confirmation, what's next). If those screens weren't captured, say so.
- Buttons: **I submitted it** (marks step Done, shows map), I'm stuck, Back to map.
The plugin never clicks submit, sign, pay, add to cart, or types identifiers.

## 7. Picking up where the owner left off
The owner carries their own progress. Never search or read past chats, chat summaries, memory or the owner's files to find it, and never save it anywhere yourself.
1. If the owner pastes a Progress line, show the map already marked.
2. If not, show **Pick up where you left off**: "Been here before? Paste your last Progress line, or tap the steps you've already finished." Tappable list of the core steps plus CBE and Supply Schedule, a live "Next step" line, and "Show my map."
3. After every Done, add one recap line: "Progress: Done: A, B. Next: C." Tell the owner once to copy it and paste it into a new chat to pick up where they left off.
Put only step names and dates in the line. Never include tax IDs, addresses, account numbers or documents.

## 8. Text fallback (when visuals can't render, e.g. ChatGPT)
- Map as an indented list with ✓, →, and blank markers.
- Trees as a numbered choice list ("Reply 1, 2, 3 or 4").
- Cards as the same headings in plain text, with the folded questions shown only if the owner replies "questions."
- Buttons as replies: "done", "back", "stuck", "map".

## 9. Look and words
- Plain language; explain any government term the first time with an everyday example.
- Colors: Done green, Next amber, To do gray dashed, warnings amber, errors red, You do this part amber badge.
- No em dashes.
- One action per card. If a card has more than about 8 questions in its fold, split it.

## 10. Accuracy
- Every dollar amount and time period in a card carries a [fact: id] tag.
- Exact field labels come from the verified screen cards and live category inventory. Do not invent labels, choices or steps.
- Screens not captured are described as "not recorded yet; follow what the site shows."
