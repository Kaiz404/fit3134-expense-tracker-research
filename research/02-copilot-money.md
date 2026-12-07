# Copilot Money (copilot.money): competitor deep dive

Researched 7 Dec 2026. Role in the slide: **global player**, the design-led, paid, Apple-first PFM app that grew on Mint's shutdown. It is not available in Australia.

**One-line description.** Copilot Money is a paid, ad-free iPhone/Mac/web app that pulls all your US bank, card and investment accounts into one place and auto-categorises your spending with a model that learns from your corrections.

---

## 1. Company snapshot

| Item | Fact | Date | Source |
|---|---|---|---|
| Founder and CEO | Andrés Ugarte, from Chile. Eight years at Google, last in the Area 120 experimental products division. Left Google in 2018 | Jan 2020, Mar 2024 | [TechCrunch 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/), [Series A post](https://copilot.money/series-a) |
| Co-founder | Gabriel, a friend from engineering school. Public launch Jan 2020 | Mar 2024 | [Series A post](https://copilot.money/series-a) |
| HQ | New York. Hiring in NYC and Santiago | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/), [Series A post](https://copilot.money/series-a) |
| Team size | 2 people at launch. 8 in an undated Apple Developer Spotlight | Jan 2020; undated | [TechCrunch 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/), [Apple Developer Spotlight](https://apps.apple.com/us/iphone/story/id1574246416) |
| Early funding | Bootstrapped by selling Google shares, then a $250k angel round | Jan 2020 | [TechCrunch 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/) |
| Series A | **$6M led by Adjacent** (Nico Wittenborn, an investor in Revolut, Calm and BeReal). Angels include Scott Belsky (Adobe), Mathilde Collin (Front), Immad Akhund (Mercury), Lenny Rachitsky and Jeff Weinstein (Stripe). Earlier funds were Ludlow, Restive, Shrug, Path Ventures and Exponent Founders Capital | 21 Mar 2024 | [Series A post](https://copilot.money/series-a), [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| Total VC raised | **$10.5M** | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| Profitability | "Copilot achieved profitability in 2023" | Mar 2024 | [Series A post](https://copilot.money/series-a) |

Founder origin story (problem evidence). Ugarte said in 2020 that other apps "never felt smart because they would make the same mistakes again" ([TechCrunch 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/)). He chose a subscription because early users said: "Please don't sell my data or put in ads. I'm willing to pay a few bucks for this service" ([Apple Developer Spotlight](https://apps.apple.com/us/iphone/story/id1574246416)).

## 2. Traction numbers

| Metric | Value | Date | Source |
|---|---|---|---|
| Paying subscribers | **100,000+** | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/), [Series A post](https://copilot.money/series-a) |
| Engagement | "a majority" open the app at least once a day. **20% are "heavy users"** who open it 5 to 10 times a day | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| Growth from Mint's closure | Mint's shutdown announcement (2 Nov 2023) was Copilot's "biggest day ever". It "grew more in the last 4 months than in our first 4 years" | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/), [Series A post](https://copilot.money/series-a) |
| Savings per user (company claim) | Users save **5% on average** after starting. Ugarte's example is $5,000 a year on a $100k income | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| Accounts linked per user | **10 on average** | Mar 2024 | [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| ML impact | Personalised categorisation cuts manual re-categorisations **"in half"** | Mar 2024 | [Series A post](https://copilot.money/series-a) |
| Investments feature effect | "The moment we launched this feature, our user base began growing significantly faster" (no number given) | undated | [Plaid customer story](https://plaid.com/customer-stories/copilot/) |
| App Store rating (US) | **4.8 stars from 31K ratings**. Apple Editors' Choice | Dec 2026 | [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) |
| Institutions supported | 16,000+ US institutions | Dec 2026 | [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651), [FAQ](https://www.copilot.money/faq) |

No subscriber figure after March 2024 is published. Revenue is not disclosed. A rough floor is 100k subscribers × about $95 a year ≈ $9.5M ARR (inferred, March 2024). It assumes all subscribers are annual at list price, so treat it as an order of magnitude only.

## 3. Pricing

| Plan | Price | Source and date |
|---|---|---|
| Launch price | $2.99 a month | [TechCrunch, Jan 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/) |
| Public list price | $95 a year or $13 a month | [Mezzi, updated 26 Sep 2026](https://www.mezzi.com/blog/copilot-money-2026-pricing-change-what-annual-subscribers-should-do). Users cite "$95/yr" as recently as 1 Dec 2026 ([App Store review feed](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1447330651/sortby=mostrecent/json)) |
| App Store in-app purchases now | **$109 a year, $18 a month** | [App Store US, Dec 2026](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) |
| Trial | 1 month free. No free tier | [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651), [FAQ](https://www.copilot.money/faq) |
| Households | Up to 2 extra people at no extra cost, from 2 Dec 2026 | [Dispatch: Households](https://www.copilot.money/dispatch/copilot-for-households) |

The $109 and $18 App Store prices look like a price rise that came with Households (inferred). No announcement was found, and the official pricing page renders its prices client-side, so I could not read them.

## 4. Platform strategy: Apple-only, then web, still no Android

| Date | Milestone | Source |
|---|---|---|
| Jan 2020 | iOS-only public launch. "Those holding out for desktop or Android support might have to wait" | [TechCrunch 2020](https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/) |
| 2023 or earlier | Mac app. Ugarte credits the "launch of our desktop app" for reaching profitability | [Series A post](https://copilot.money/series-a) |
| Mar 2024 | Series A raised "to accelerate our Web and Android efforts". Android was asked for so users could "share it with family and friends". Goal was "by the end of the year" | [Series A post](https://copilot.money/series-a), [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| 31 Oct 2024 | Native iPad app | [Dispatch index](https://www.copilot.money/dispatch) |
| 15 Dec 2025 | **Web app launches**, about 21 months after the Series A | [Dispatch: Hello, Web](https://www.copilot.money/dispatch/web-app) |
| 2 Dec 2026 | Households (multi-login) on Web, iPhone, Mac and iPad. This is the "share with family" need that Android was meant to solve | [Dispatch: Households](https://www.copilot.money/dispatch/copilot-for-households) |
| Dec 2026 | **Still no Android app.** A Google Play search for "copilot money" returns only Microsoft Copilot and unrelated apps | [Google Play search](https://play.google.com/store/search?q=copilot%20money&c=apps), [App Store "Available on iPhone, iPad, Mac, and Web"](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651) |

The Apple bet is deliberate. Ugarte: "having a native Swift app makes a difference the moment you start interacting with it" ([Apple Developer Spotlight](https://apps.apple.com/us/iphone/story/id1574246416)). The cost is that the Android promise slipped by 2+ years. Web plus Households is the workaround for mixed-device couples (inferred).

## 5. Design-led positioning

- **Apple Design Awards 2024 finalist** in the Innovation category, for iPhone and Mac ([Apple ADA 2024](https://developer.apple.com/design/awards/2024/)).
- **Apple Editors' Choice.** Apple's blurb: "an interface that's a genuine joy to use... its smart algorithms, driven by machine learning, are especially adept at automatically categorizing transactions. Neat trick: The app scours your transactions to uncover recurring charges you might be overlooking" ([App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).
- The listing also claims a Webby Award, an Apple "Must-Have Finance Apps" feature and an MKBHD quote ("An app that I love and use"). These are self-reported and I did not verify them separately ([App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).
- Design keeps up with iOS. It shipped a "Liquid Glass" refresh for iOS 26 on 15 Sep 2025 ([Dispatch index](https://www.copilot.money/dispatch)). Lagging, though, is punished. See the iPhone Duo backlash in section 9.

## 6. Key features and how they work

### ML auto-categorisation that learns from corrections (core differentiator)
- **5 Sep 2023, "Copilot Intelligence for Spending".** "Each Copilot user gets their own AI model". It predicts categories "based on transactions users have reviewed in the past". When it is wrong, it puts "the top two guesses at the front of the list" ([Dispatch: Copilot Intelligence](https://www.copilot.money/dispatch/copilot-intelligence)).
- An Apple spotlight says categorisation ran "on your device, not in the cloud" (undated, so possibly pre-2023) ([Apple Developer Spotlight](https://apps.apple.com/us/iphone/story/id1574246416)).
- Deterministic layer: name rules and "related transaction rules" with a preview before bulk changes, shipped 12 Oct 2023 ([Dispatch: rules](https://www.copilot.money/dispatch/transaction-category-rules)).
- **"To Review" loop.** New transactions land in a review queue. Confirming or fixing them trains the per-user model ([Dispatch: Copilot Intelligence](https://www.copilot.money/dispatch/copilot-intelligence), [HN user 2022](https://news.ycombinator.com/item?id=31607864)).
- Measured value: about 50% fewer manual re-categorisations (company, Mar 2024). One user reports: "I only have to manually change maybe 2-4 transactions a month" (JLeeCPA, 5 stars, 6 Oct 2026, [feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json)).

### Recurring and subscription detection
- Apple's editors highlight it as the "neat trick" ([App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)). The listing promises "Subscription and bill tracking, including the ones you forgot about".
- In practice it uses filters. "A recurring can only be created from an existing transaction". Recurring income "is not supported". Recurrings count as spent before they post ([Recurrings FAQ, Sep 2026](https://help.copilot.money/en/articles/10244751-recurrings-faq)). Since Oct 2026 the Money Assistant also "detects recurring bills" with user approval ([App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).

### Investment tracking
- Holdings, intraday updates and market-index benchmarks, plus crypto (direct Coinbase integration) and manual real-estate accounts ([FAQ](https://www.copilot.money/faq), [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).
- It was a growth lever: launching investments made the "user base beg[i]n growing significantly faster" ([Plaid customer story](https://plaid.com/customer-stories/copilot/)).

### AI layer (2026)
- Money Assistant beta Apr 2026, general availability 27 Oct 2026 on iPhone. It is an agent that recategorises, matches refunds and rebalances budgets, and "checks with you before making any changes" ([Dispatch: Money Assistant](https://www.copilot.money/dispatch/meet-your-money-assistant)). It offers selectable "personalities", including a "Roast me" mode ([pricing page](https://www.copilot.money/pricing)).
- MCP connector, 3 Nov 2026. Read-only access to Copilot data from Claude, ChatGPT, Cursor and Codex ([Dispatch: Connector](https://www.copilot.money/dispatch/copilot-money-connector)). The origin was users exporting data "into ChatGPT and having conversations about their finances" ([TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/)).

### Mint-switcher hooks
- Mint transaction import (13 Feb 2024) and Apple Card, Apple Cash and Savings support (5 Mar 2024), shipped right around Mint's 23 Mar 2024 shutdown ([Dispatch index](https://www.copilot.money/dispatch)).

## 7. Data aggregators and sync reliability

- **Aggregators.** "We connect most institutions via Plaid, but we also use Mastercard, MX, and Akoya for some institutions that are not available with Plaid". It also has direct integrations with Apple, Capital One, Public and Coinbase ([Help, 5 Nov 2026](https://help.copilot.money/en/articles/10768078-how-do-you-get-my-financial-data)). MX and Finicity search has existed since 14 Nov 2023 ([Dispatch](https://www.copilot.money/dispatch/mx-finicity-search)).
- **Fragility is acknowledged.** Copilot warns against deleting and reconnecting an account: "we delete all associated account data, including balance history" ([Help](https://help.copilot.money/en/articles/10768078-how-do-you-get-my-financial-data)). Plaid's own case study says "integrations often experience frequent interruptions" ([Plaid](https://plaid.com/customer-stories/copilot/)).
- **Product responses.** Connections Management (v4.02, Apr 2024) to "troubleshoot any connections that may have gone stale" ([Dispatch](https://www.copilot.money/dispatch/connections-management)). A "Reverify anytime" button shipped in v9.0.0, Dec 2026 ([App Store version history](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).
- **Blame-shifting hurts.** Developer reply to a one-star Amex sync review: "this data aggregator issue". The user's reply: "Plaid's issue is Copilot's issue from end user perspective" (fes3507, 24 Nov 2025, [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)).

## 8. Australia availability

- **Not available.** The AU App Store URL returns HTTP 404, while the US URL returns 200 (checked 7 Dec 2026). The CA and GB storefronts also return 404 ([US listing](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)). The listing says "US financial institutions only".
- The official position: "we only support US financial institutions and as such are only available in the US App Store". The app supports USD only, with no currency conversion ([Help: International, Mar 2025](https://help.copilot.money/en/articles/10715424-international-currency)).
- **Demand signal.** On Copilot's "which country next" leaderboard, **Australia ranks #3 with 1,165 votes**, behind Canada (5,074) and the UK (2,157). New Zealand has 150 ([Country Leaderboard, Dec 2026](https://copilot.money/country-leaderboard)). Australians are actively asking for a Copilot-grade app.

## 9. User voice

**Method.** Reddit (r/CopilotMoney, r/personalfinance) was **not reachable** this session. The search tool blocks reddit.com and direct fetches were refused. There are no Reddit quotes below, so this is a gap to fill by hand. As a substitute I pulled Apple's public US review feed for Copilot: 200 unique reviews dated 26 Jan to 5 Dec 2026, from pages 1, 3, 8 and 9 of the most-recent feed (the other pages were rate-limited). I tagged them by keyword with a script, plus Hacker News comments.

**Recent sample vs lifetime rating.**

| Rating | 1 star | 2 stars | 3 stars | 4 stars | 5 stars | Mean |
|---|---|---|---|---|---|---|
| 200 recent reviews (2026) | 42 | 18 | 16 | 20 | 104 | **3.63** |
| Lifetime (31K ratings) | | | | | | **4.8** |

Why the gap. Text reviews skew towards complainers compared with star-only ratings. A cluster of 9 one- and two-star reviews in Nov to Dec 2026 is about one missing feature, iPhone Duo screen support. Still, 30% of 2026 written reviews are one or two stars. Read this as a sign that sentiment among long-time users is cooling (inferred).

**Keyword themes in the 200 reviews** (crude regex, so counts overlap):

| Theme | Mentions | Of which 1-2 stars |
|---|---|---|
| Design, UI, intuitive | 45 | 9 |
| Sync, connect, Plaid | 35 | **13** |
| Price, cost, worth | 35 | 9 |
| Categorisation | 33 | 9 |
| Support | 33 | **12** |
| AI, assistant | 20 | 6 |
| Investments, net worth | 19 | 2 |

### What users love (verbatim)
- "It's almost hands off the AI categorization is so good. I only have to manually change maybe 2-4 transactions a month." JLeeCPA, 5 stars, 6 Oct 2026, a CPA who switched from Mint ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json))
- "I have 24 linked accounts across cards, depository, and investments, including 9 investment accounts, and Copilot keeps it all in one place." Kneelor, 5 stars, 18 Feb 2026 ([feed p9](https://itunes.apple.com/us/rss/customerreviews/page=9/id=1447330651/sortby=mostrecent/json))
- "I test drove this and Monarch side by side and imo Copilot is the way to go... it learns your behavior very quickly and nearly takes over." CB9972Y2K, 5 stars, 3 Apr 2026 ([feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- "My wife and I have been using this app... so much better than having to share access or get her signed up to view all of the various accounts separately." AJBeastro, 4 stars, 6 Oct 2026 ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json))
- "It's designed so well that it somehow got me to take the time to label my transactions & set my budget, where with Mint/YNAB I would just add my accounts & not do anything else." HN, 6 Feb 2024 ([HN](https://news.ycombinator.com/item?id=39276366))
- "no intrusions of advertisements and no 'suggestions' on 'superior' money management." chndvl, 5 stars, 18 Sep 2026 ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json))

### Why users churn (verbatim)
- **Sync breaks.** "When those [3rd party integrations] go down (at a frequency of: A LOT) you are blind to your money trail... bank connections falter for weeks or months." J Langer, 2 stars, 31 Mar 2026 ([feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- **Sync breaks.** "when you reverify accounts it adds a new account and eliminates the history... I constantly can't trust the information it is showing... not renewing this year." ryanssg, 1 star, 10 Nov 2026 ([feed p1](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1447330651/sortby=mostrecent/json))
- **Daily re-auth.** "Lately my bank has needed DAILY verification... It's my husbands email with two factor authentication so I always have to ask him for the code." Emb010514, 4 stars, 21 Feb 2026 ([feed p9](https://itunes.apple.com/us/rss/customerreviews/page=9/id=1447330651/sortby=mostrecent/json))
- **Price vs stagnation.** "I've had copilot since 2021, and I'm finally canceling. Since then there have been no substantial new features, and I'm paying $96/year." wesley43210, 2 stars, 15 Sep 2026 ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json))
- **Price for low-income users.** "it asked me to pay a obscene subscription for the basic use of an app that most use to save money... make it cheaper like $5 a month." ValoraAura, 1 star, 18 Mar 2026 ([feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- **Categorisation misses.** "it categorizes my direct deposit paycheck... as an Insurance payment. So basically it underrepresents my income by about 95%." BadgerFan98, 2 stars, 14 Mar 2026 ([feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- **Categorisation misses.** "for $95 a year, it seems like AI should at least have a GUESS... Years later, I'm still manually categorizing virtually every transaction." Shelbssss20, 4 stars, 1 Dec 2026 ([feed p1](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1447330651/sortby=mostrecent/json))
- **Design over function.** "Looks pretty but utility is pretty low... Deprioritize prettiness for its own sake." Dale2185, 2 stars, 12 Sep 2026 ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json))
- **Platform lag.** "between the delay in iPhone Duo support and the recent addition of a useless AI assistant I no longer feel like my subscription is going towards... features that improve the user experience and I plan on cancelling." Ethan Waite, 1 star, 16 Nov 2026 ([feed p1](https://itunes.apple.com/us/rss/customerreviews/page=1/id=1447330651/sortby=mostrecent/json))
- **History limits.** "it only imported about three months of transaction history." Aximus101, 2 stars, 10 Sep 2026. "Cannot import historical Quicken data." RioNapo, 1 star, 24 Mar 2026 ([feed p3](https://itunes.apple.com/us/rss/customerreviews/page=3/id=1447330651/sortby=mostrecent/json), [feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- **Support and refunds.** "They also refused to refund the renewal even though the core feature of the app is broken." JU1CYCOOP, 1 star, 9 Mar 2026 ([feed p8](https://itunes.apple.com/us/rss/customerreviews/page=8/id=1447330651/sortby=mostrecent/json))
- **iOS-only.** No 2026 App Store review complained about Android. That is selection bias, since Android users cannot review an iOS app. The demand is visible in the company's own words ("customers were asking for an Android app so they could share it with family and friends", [TechCrunch 2024](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/)) and in the 2024 to 2026 slip.

## 10. Slide-ready summary (criteria 2a to 2c)

| Criterion | Copilot Money |
|---|---|
| Problem | Existing PFM apps were ad- or data-funded, clunky and "never felt smart because they would make the same mistakes again" (Ugarte, 2020) |
| Solution | A paid, ad-free, native-Apple aggregator with per-user ML categorisation, a review queue, recurring detection, investments and net worth, and now an AI agent |
| Target user | US iPhone/Mac owners with many accounts (10 on average) who want to be hands-on. Ex-Mint users. Couples (Households, Dec 2026). Investors who want net worth alongside spending |
| Paying customer | Same as the user, paying about $95 to $109 a year. No B2B revenue beyond an "Offer Copilot to employees" interest form ([Series A post](https://copilot.money/series-a)) |
| Key success feature | **Design and ML categorisation that learns per user**, which turns daily review into a habit |
| Measurable value | 100k+ subscribers and profitable (2023 to Mar 2024). Majority open it daily and 20% open it 5 to 10 times a day. Re-categorisations cut by about 50%. Users save 5% on average (company claim). 4.8 stars on 31K ratings. ADA 2024 finalist. Editors' Choice. $10.5M raised |

## 11. Gaps and opportunities for a new entrant (Australia-focused)

1. **Copilot-grade app for Australia.** Copilot is US-only and USD-only. Australia is its #3 most-requested country (1,165 votes). An Australian entrant can own "Copilot polish on CDR (Open Banking) rails" before Copilot localises.
2. **Sync trust as the product.** The top driver of one-star reviews is broken or stale connections and duplicates after reconnecting. Copilot blames the aggregator. An entrant that shows connection health, keeps history across reconnects and explains delays honestly targets the main churn reason. Australia's CDR is a regulated API, not screen-scraping, which may make this more achievable (inferred, to be checked in the AU research).
3. **Cross-platform from day one.** Copilot promised Android in March 2024 and still has none in December 2026. Its own stated reason, sharing with family, is common in Australia, where Android holds a large share (inferred; verify the share figure). A web or Android-first household app removes the mixed-device blocker.
4. **Categorisation that works from day one.** Long-time users still recategorise "virtually every transaction", and payroll gets misread as insurance. Merchant-level enrichment tuned to local merchants plus user rules (payee renaming and amount rules are requested) beats per-user cold-start ML.
5. **Price for the price-sensitive.** No free tier and about $95 to $109 a year push out students and low-income users ("make it cheaper like $5 a month"). That is the segment a Monash team can reach. A freemium or student tier is open space.
6. **Depth beyond tracking.** Requests include income categories, recurring income, YTD reports filtered by category, tax-time exports, importing more than 3 months of history, and future cash-flow planning ("plan future payments"). These are the gaps that make power users outgrow it.
7. **Ship velocity as a retention lever.** "No substantial new features" and "falling far behind" comments, and the Duo backlash, show that subscribers treat the fee as paying for visible progress. A public changelog and fast response to new devices matter.

## Source list (all opened 7 Dec 2026)
- https://copilot.money/series-a
- https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/ (fetched via https://techcrunch.com/?p=2681495)
- https://techcrunch.com/2020/01/16/copilot-is-a-subscription-personal-finance-tracker-aiming-to-kill-mint/
- https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651
- https://apps.apple.com/us/iphone/story/id1574246416
- https://developer.apple.com/design/awards/2024/
- https://itunes.apple.com/us/rss/customerreviews/page=1/id=1447330651/sortby=mostrecent/json (and pages 3, 8, 9)
- https://www.copilot.money/dispatch and posts: web-app, copilot-for-households, copilot-intelligence, transaction-category-rules, meet-your-money-assistant, copilot-money-connector, mint-import, connections-management, mx-finicity-search
- https://www.copilot.money/faq, https://www.copilot.money/pricing, https://copilot.money/country-leaderboard
- https://help.copilot.money/en/articles/10768078-how-do-you-get-my-financial-data
- https://help.copilot.money/en/articles/10715424-international-currency
- https://help.copilot.money/en/articles/10244751-recurrings-faq
- https://plaid.com/customer-stories/copilot/
- https://www.mezzi.com/blog/copilot-money-2026-pricing-change-what-annual-subscribers-should-do
- https://play.google.com/store/search?q=copilot%20money&c=apps
- HN: https://news.ycombinator.com/item?id=39276366, https://news.ycombinator.com/item?id=31607864, https://news.ycombinator.com/item?id=39062900
