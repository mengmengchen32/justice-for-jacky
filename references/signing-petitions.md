# Signing petitions for the person (checked Dec 11, 2026)

Claude can fill in and submit petitions **for the person it's talking to**, with that person's own name and email, after they've said yes to each petition. This needs a browser tool: Claude in Chrome, a Playwright browser, or computer use. Without one, give the links and let them sign themselves.

## Who can be signed for
- **Only the person in this conversation**, with details they typed themselves.
- Never sign for anyone else. If they say "sign my mom up too," give them the links or the skill to share instead; their mom signs for herself.
- Never make up or guess a name or email, never sign twice on the same petition, and never sign from a list.

## Before signing: one confirmation
1. **Petitions.** They pick from contacts.md. For each one, give 2–3 lines on what it demands, in neutral words. Mention that some petitions use very strong language about the suspects, and offer to show the full text. They should know what their name goes on.
2. **Their details.**
   - First and last name (Chinese names are fine; use whatever they want to appear).
   - Email.
   - City, state and zip (change.org needs a location).
   - Whether their name should be **shown publicly**. Both sites default to showing it, so ask.
   - Optionally, one line for "why are you signing" (everyonelawyer has this field). Offer to draft it in their voice.
3. **Confirmation.** Show one table before doing anything: each petition, the exact values going into each field, and each checkbox setting. Get a clear "yes."

## Signing
Go one petition at a time, in a visible browser window so the person can watch. After each one, report what the page said.

### change.org
- Fields: `firstName`, `lastName`, `email`, then a **location button**. The location is guessed from the internet connection, which is often wrong, and is always wrong when Claude runs in the cloud. Click it and set their own city or zip.
- Checkbox `public` ("Display my name on this petition") starts **checked**. Set it to match their choice.
- Click **Sign petition**.
- Afterwards change.org may ask for a donation ("chip in"), a share, or more petitions. Decline or close each one. **Never pay.**
- If it asks them to confirm by email, tell them to click the link in their inbox, or the signature may not count.

### everyonelawyer.com (form `#petitionForm`)
- Fields: `name` (full name), `email`; optional `city`, `state`, `affiliation`, `comment` ("Why are you signing?").
- Checkbox `show_name` ("Show my name in the public list") starts **checked**. Set it to match their choice.
- Checkbox `standing_consent` ("add my name automatically to future petitions") starts **unchecked**. **Leave it unchecked** unless they explicitly ask for it after you've explained what it does.
- Click **Sign the petition**.
- The thank-you box offers Donate, Share and "No thanks". Pick **No thanks**. Donations here go to the site's nonprofit, not the family.

## Stop and hand over when
- **There's a CAPTCHA** or "are you human" check. Ask them to solve it in the open window; never try to get around it.
- **A login, an account, a password or a phone number is asked for.** Don't create accounts or set passwords for them.
- **The page looks different from this file**, or anything asks for payment or ID. Describe what you see and let them decide.
- **The site says they've already signed.** Stop: that's done.

## Afterwards
List each petition as **signed** (with the page's confirmation text), **needs your action** (CAPTCHA, email confirmation), or **skipped**.

Don't keep their details anywhere after the session: nothing in memory files or notes.
