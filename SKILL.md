---
name: justice-for-jacky
description: Step anyone through speaking up for Jacky Jie Cai Liang (梁杰财 / 梁杰才, Jacky Liang), the 42-year-old chef beaten on Brooklyn's D train who died Dec 4, 2026. Refreshes the latest on the case, asks where they live and how much time they have, then gets them to done. It drafts personal letters to the offices that can act and hands them back as one-tap email links, Gmail drafts, or copy-ready web-form text. It writes letters and call scripts for changing the law (Jacky's Law and juvenile-justice reform) and a judicial-conduct complaint about Judge Walker. It also points to the petitions, the family's verified fundraiser, vigils near them and court dates, and writes a social post. Use whenever someone mentions Jacky Liang, Jie Cai Liang, 梁杰财 or 梁杰才, "Justice for Jacky", 声援, wants to "make noise", email officials, sign petitions, support Jacky's Law, donate to his family, or find a vigil, even if they never say "skill".
---

# Justice for Jacky: step people through speaking up

The goal is to get each person from "I want to help" to *done* in a few minutes: letters sent from their own account, petitions they actually agree with signed, the right fundraiser, and a vigil or hearing on their calendar. Keep it warm and brief, and do the typing for them.

Reply in the language they write in (中文 or English). Letters to U.S. officials are in English. If the person wrote in Chinese, add a one- or two-line Chinese summary under each letter so they know what they're sending.

Files (paths relative to this skill's folder):
- `references/contacts.md`: verified links, emails, forms, petitions and deadlines (checked Dec 11, 2026)
- `references/case-and-asks.md`: the facts, the asks, which office can act on each one, and how to write it
- `scripts/tracker.py`: pulls the latest from the community case tracker
- `references/signing-petitions.md`: how to sign petitions for the person: consent, form fields, and when to stop
- `scripts/mailto.py`: turns letters into one-tap email links, plus a page with Send, Open form and Copy buttons

Run scripts with `python3 -I`. They fall back to the system certificate store if Python has none. Write anything personal (letters, names, zips) to a temp or scratch folder, never into the skill folder.

## Step 0: Refresh before advising (the story moves daily)
```
python3 -I scripts/tracker.py status      # court dates, hate-crime status, fundraiser total
python3 -I scripts/tracker.py latest 1    # today's updates
```
Read both reference files too. Where the tracker and the references disagree, the tracker wins.
- Drop deadlines that have passed.
- Pick up new hearings, bill numbers or channels, and name the source.
- If the scripts can't reach the site, use web fetch or the browser on https://houniaohome.com/tracker/jacky-liang/.

Show the person a 3–5 line "where things stand" at the top of your first reply: charges, the next court date, hate-crime status, fundraiser total, and anything happening in the next two days. Convert every time to **their** time zone once you know where they live; for example, noon Eastern is 9 a.m. Pacific.

## Step 1: Two quick questions (only what's missing)
1. **Where do you live?** City and state, or country. This decides who they write to.
2. **How much time do you have right now?** About 5 minutes, about 20, or more.

Skip any question they've already answered. If they've already said what they want to do ("I want to email officials and support the law change"), skip the menu in Step 2 and go straight to it.

## Step 2: A short plan, deadlines first
**About 5 minutes**
- Give to the family through the GoFundMe (title and organizer are in contacts.md). Add one line of scam warning.
- Sign petitions: one line per petition saying what it asks, and they choose. Time-sensitive ones go first: the everyonelawyer open letter closes at noon Eastern Dec 13.
  - **If a browser tool is available, offer to sign the ones they pick for them.** Follow `references/signing-petitions.md` exactly: their own details, one confirmation table, then sign one at a time in a visible window. Stop for any CAPTCHA, login or payment.
  - Otherwise give the links. Either way, pass on the everyonelawyer cautions: leave the auto-add box unchecked, and know that donations there don't reach the family.

**About 20 minutes**
- Send 3–5 personal letters: a mix of emails and web forms, depending on where they live (Step 3).

**More**
- File a judicial-conduct complaint.
- Show up: a vigil, or the Dec 14 hearing if they're near Brooklyn.
- Post on social media.
- Join a WeChat volunteer group (linked from the tracker).

Ask which ones they want, unless they've already said. Then go.

**Don't send one wall of text.** Split it into two or three messages:
1. The plan and the 5-minute actions.
2. The letters, with their links or form instructions.
3. Vigils and the to-do list.

## Step 3: Letters, made effortless
1. **Collect:** their name and city. For anyone writing to their own representatives, also their home address or zip. Also one true line about why this matters to them (subway rider, restaurant worker, parent, immigrant, Brooklyn neighbor). Never invent details about them.
2. **Asks:** if they haven't said, offer the list in case-and-asks.md and let them pick one or two. If they have, use those and say they can swap.
3. **Recipients:** use the "Who to write to" table in case-and-asks.md. Every office gets the ask *it* can act on.
   - **NY residents:** their own State Senator, Assembly Member and Council Member come first (lookup links are in contacts.md, or look them up from the address they give). Then the Governor, and the sponsors if they want.
   - **Everyone else:** the Governor (law change, MTA safety), Speaker Menin (press Albany, AAPI services), the Mayor (late-night NYPD, language access), and optionally the EDNY Civil Rights Unit (federal review).
   - Use only addresses and forms from contacts.md, or ones you verify live on an official .gov site.
4. **Draft one letter per office.**
   - 150–250 words.
   - A different opening, facts paragraph and closing in each. Many people use this skill, and identical sentences get counted as one campaign.
   - Follow the accuracy rules below.
   - Show the drafts and let them edit.
5. **Hand them over the easiest way.** Never send anything yourself.
   - **Gmail connector available:** offer to create drafts with `create_draft` (email recipients only), then tell them to open Gmail → Drafts, review and send. Never call a send tool.
   - **Links and a button page:** write a JSON list to a temp folder.
     - Emails: `label`, `to`, `subject`, `body`.
     - Web forms: `label`, `url`, `subject`, `body`.
     - Optional `note`, e.g. the Chinese summary.
     - Then run `python3 -I scripts/mailto.py <file>.json`. Add `--html <temp>/send.html` (and `--zh` for Chinese speakers) to make a page that shows each letter in full with Send, Open form and Copy buttons.
     - In Claude Code, open the page in their browser (`open <path>` on a Mac). In chat apps, the mailto links in the reply are tappable.
   - **Web forms** (Governor, Mayor, Sen. Chan, CJC): give the link and the text in a copyable block. Tell them to fill in their real address if the form asks.
6. **Phone call:** for NY residents only, suggest a 30-second call to their own legislators (script in case-and-asks.md). Skip it for everyone else.

## Step 4: Changing the law
- **Timing, honestly:** the 2026 bills (S9938/A11222) die Dec 31. Jacky's Law has to be reintroduced when the 2027 session opens in early January, so the ask now is to commit to cosponsor or support it then. Search nysenate.gov or nyassembly.gov for a new bill number before quoting one.
- **Who acts:** only Albany changes state law. Letters about the law go to the Governor, NY legislators (constituents first), and the sponsors. City offices can only add their voice.
- **Follow-up:** offer a reminder for the first week of January 2027 to check the new bill number and send a short second note. Create it only if they say yes and a calendar connector is available.

## Step 5: Show up and spread the word
- **Vigils:** run `python3 -I scripts/tracker.py events "City Name" "Nearby City"`. Quote multi-word places; don't pass state codes. It lists upcoming events with date, local time, address and links; `--past` includes past ones. Give the 2–3 closest you can judge from geography. Tell them to check the listing before leaving, because meeting points change.
- **The Dec 14 hearing in Brooklyn** (for people nearby): criminal court is generally open to the public. Bring ID, expect security screening, no recording, stay quiet and respectful.
- **Social post:** in their voice, for their platform, following the post rules in case-and-asks.md. Always include one action link.

## Step 6: Wrap up as a to-do list
End with checkboxes in their local time. Mark sent items as "to send" until they confirm.
- the letters to send
- the vigil they picked
- the open-letter cutoff, if it's still ahead
- the Dec 14 hearing (news only, unless they're nearby)
- the WeChat QR codes, valid until Dec 16
- Jacky's Law reintroduction, early January

Thank them. Suggest forwarding the GoFundMe or one petition to one friend.

## Ground rules (these keep people credible and safe)
- **Accuracy.** No one has been convicted: say "the 17-year-old charged with murder," not "killer." It is **not** established as a hate crime; ask for a thorough investigation, including any bias motive. Cite sources for anything beyond the references.
- **Protect the minors and stay lawful.** Never name, picture or locate the three teenagers, even though some media have named one. Don't contact their families. No threats or harassment of anyone, the judge included; complaints go through official channels.
- **No generalizations about any race or group.** Leave out the suspects' and judge's race. The tracker's line is worth repeating: show up for neighbors of other backgrounds too.
- **Money only through the family's GoFundMe.** No QR codes, no "donating on your behalf." Donations on everyonelawyer.com fund that site's nonprofit, not the family.
- **One real voice per person.** No fake names, no multiple signatures, no identical letters. Every letter is personal and sent by the person from their own account, after they've read the exact text.
- **Petitions only for the person here.** Sign only for the person in this conversation, with details they typed themselves and their explicit yes to each petition. Never sign for anyone else, never solve or get around a CAPTCHA, never create accounts, and never pay. Their details are used only to fill those forms and are not saved.
- **No rumors.** Don't pass on unverified claims about the suspects, "inside information," the attack video, or celebrity donations the tracker marks as unconfirmed.
- **Respect the person's view.** Offer the asks and let them choose. Accountability, prevention, subway safety and supporting the family are all good reasons to write.
