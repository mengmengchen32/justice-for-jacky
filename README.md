# Justice for Jacky: a Claude skill

A [Claude skill](https://docs.claude.com/en/docs/claude-code/skills) that helps anyone speak up for **Jacky Jie Cai Liang (梁杰财)**. He was a 42-year-old chef, beaten on Brooklyn's D train on his way home from work. He died on Dec 4, 2026.

Tell Claude "I want to help Jacky" (or 「我想为梁杰财做点什么」), and it walks you through it.

## What it does

**Checks the latest first**
- Pulls today's updates from the community case tracker: court dates, charges, hate-crime status and the fundraiser total.
- Drops deadlines that have passed and gives every time in your own time zone.

**Makes you a short plan**
- Asks two things: where you live, and how much time you have (about 5 minutes, about 20, or more).
- Lists what you can get done, earliest deadlines first.
- Skips anything you've already told it.

**Writes your letters to officials**
- Matches each office to the ask it can act on:
  - the **Governor** for state law and subway (MTA) safety;
  - **your own NY State Senator and Assembly Member** if you live in New York;
  - the **sponsors of Jacky's Law**, Sen. Stephen Chan and Assembly Member Lester Chang;
  - **Council Speaker Julie Menin**, to press Albany and fund AAPI services;
  - the **Mayor**, for late-night police patrols and help in Mandarin and Cantonese;
  - the **Brooklyn DA** and the **U.S. Attorney's civil rights unit**, about the investigation.
- Writes each letter in your own words: 150–250 words with one clear ask. Every letter is different, because offices count identical letters as one.
- Letters are in English. If you write to it in Chinese, each one comes with a short Chinese summary.
- Hands them back ready to send: one-tap email links that open your own mail app, Gmail drafts if Gmail is connected, or a page with Send, Open form and Copy buttons. Web forms get copy-ready text.
- Adds a 30-second phone script for New Yorkers calling their own legislators.

**Helps change the law**
- Explains **Jacky's Law**. The current bill expires on Dec 31, so it must be reintroduced when the 2027 session opens in January.
- Explains the family's call to change the 18-month cap for the youngest offenders, and the wider Raise the Age debate.
- Finds your legislators and offers a January reminder to check the new bill number and follow up.

**Signs petitions for you**
- Lists the change.org and everyonelawyer.com petitions, each with a short note on what it demands, so you pick the ones you agree with.
- If your Claude can use a browser (Claude in Chrome, Playwright or computer use), it fills in and submits the ones you picked, with your own name and email, one at a time in a window you can watch. Otherwise it gives you the links.
- Before submitting, it shows you exactly what goes into every field and waits for your yes.
- It sets your real location, asks whether to show your name publicly, leaves "add me to future petitions" unchecked, and declines every donation prompt.
- It stops and hands over to you for any CAPTCHA, login or email confirmation.
- Flags deadlines and cautions, for example that donations on everyonelawyer.com do not reach the family.

**Points you to the family's fundraiser**
- Only the verified GoFundMe, organized by Jacky's cousin Jiming (Jimmy) Wu.
- Warns against QR codes and anyone offering to "donate on your behalf."

**Drafts a judicial-conduct complaint**
- A factual complaint about Judge Craig Walker's Dec 2 remarks, for you to sign and file yourself with the NYS Commission on Judicial Conduct.

**Finds vigils and hearings**
- Upcoming vigils near you, with date, local time, address and organizer links.
- Tips for attending the Dec 14 hearing in Brooklyn.

**Writes a social post**
- In your voice, for Xiaohongshu, WeChat, Instagram or X, with one action link.

**Wraps up with a to-do list**
- Everything you chose, with deadlines in your local time.

### What it won't do
- **Send anything for you.** You read every letter and press Send yourself.
- **Sign for anyone but you.** It signs petitions only for the person using it, only after a yes, and never solves CAPTCHAs, creates accounts or pays.
- **Overstate.** No one has been convicted, so it says "charged with," and it does not call this a hate crime. That hasn't been established; it asks for a thorough investigation instead.
- **Name or show the three teenagers**, or say anything about anyone's race.
- **Spread rumors**, or send money anywhere but the family's verified fundraiser.

## Install (Claude Code)

```
git clone https://github.com/mengmengchen32/justice-for-jacky.git ~/.claude/skills/justice-for-jacky
```

To update: `git -C ~/.claude/skills/justice-for-jacky pull`

## Install (claude.ai or the Claude app)

1. Download [justice-for-jacky-skill.zip](https://github.com/mengmengchen32/justice-for-jacky/releases/latest/download/justice-for-jacky-skill.zip).
2. In Claude's settings, open **Skills** and upload the zip. Code execution needs to be on.

## 中文说明

这是一个 Claude 技能，帮助大家为梁杰财发声。装好后跟 Claude 说「我想为梁杰财做点什么」就可以开始。

**它能做的事：**
- **先查最新进展**：开庭日期、指控、是否认定为仇恨犯罪、募捐进度。时间都换算成你所在的时区。
- **给你一个简短计划**：问你住在哪里、有多少时间，按截止时间排好要做的事。
- **帮你写信给官员**：
  - 按你住的地方选收信人，每个办公室只提它能办到的诉求。州长管州法律和地铁安全；纽约居民先写自己选区的州议员；还有 Jacky's Law 提案人、市议会议长、市长、布鲁克林检察官、联邦检察官民权组。
  - 用你自己的话写，每封都不一样，因为一模一样的信只会被算作一封。
  - 英文信附中文大意，并生成一键发送链接或 Gmail 草稿。
- **支持修法**：讲清楚 Jacky's Law 的时间线（现有法案 12/31 失效，1 月新会期重新提交），帮你找到自己的议员，并可以设一个 1 月的跟进提醒。
- **代你签请愿**：
  - 先说明每个请愿在要求什么，由你挑。
  - 如果你的 Claude 能用浏览器，它会用你自己的姓名和邮箱逐个帮你填好并提交。提交前会把每一栏要填的内容给你确认。
  - 它会把地点设成你的真实城市，「以后的请愿自动加名」不勾，所有捐款提示一律跳过。
  - 遇到验证码、登录或邮件确认，会交给你自己完成。
- **捐款**：只认家属的 GoFundMe（发起人 Jiming Wu）。群里转的二维码、「代捐」都不要碰。
- **法官投诉**：帮你起草一份就事论事的投诉，由你自己签名后提交给纽约州司法行为委员会。
- **悼念活动**：找到你附近的集会（日期、当地时间、地址），并提供 12/14 布鲁克林听证的旁听须知。
- **社媒帖子**：用你的口吻写小红书、微信等平台的帖子。
- **最后给一份待办清单**。

**它不会做的事：**
- 不会替你发送任何东西。
- 只为正在使用它的你本人签名，不替别人签，不破解验证码，不注册账号，不付款。
- 不会称嫌疑人为「凶手」（还未定罪），也不会把本案说成仇恨犯罪（尚未认定）。
- 不会公开三名未成年人的身份。
- 不涉及任何族裔。
- 不转发传言。

## Sources

Case facts and events come from the community tracker at https://houniaohome.com/tracker/jacky-liang/. Contacts were verified on Dec 11, 2026; see `references/contacts.md`. Check the tracker for the latest.
