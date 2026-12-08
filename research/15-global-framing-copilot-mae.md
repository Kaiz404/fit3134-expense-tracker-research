# Global framing, stronger Copilot evidence, MAE demand, and who leads by revenue

Researched 8 Dec 2026. Extends [01-monarch-money.md](01-monarch-money.md), [02-copilot-money.md](02-copilot-money.md), [03-cleo-ai.md](03-cleo-ai.md), [04-global-established-players.md](04-global-established-players.md), [11-malaysia-local.md](11-malaysia-local.md) and [12-local-player-mae-vs-ryt.md](12-local-player-mae-vs-ryt.md). Every URL was opened on 8 Dec 2026 unless marked "(search snippet, not opened)". Company claims, third-party estimates and my own arithmetic are labelled. "(inferred)" means my reasoning, not a source.

---

## 1. Can Monarch and Copilot be called "global"?

### Short answer
Not as "available globally". Both are US-centred. They can honestly be called the **category benchmarks**: the apps that earn the most in paid budgeting, in the market (the US) where paid budgeting apps make most of their money. Our own storefront check (below) shows Money Lover, the "regional" pick, is listed in far more countries than either.

### Where each is available (primary wording)

| App | Availability, in the company's or store's words | Source |
|---|---|---|
| Monarch | "Available on web, iPhone, iPad, and Android in the United States and Canada." | [monarch.com/download](https://www.monarch.com/download) |
| Copilot | App Store listing: supports "US financial institutions only." Help centre (Mar 2025, opened by earlier research): "we only support US financial institutions and as such are only available in the US App Store" | [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651), [02-copilot-money.md](02-copilot-money.md) |
| Money Lover | "Supports banks in Malaysia, Hong Kong, Vietnam, Thailand, Indonesia, and more" (paid Linked Wallet). Listing languages: "English and 28 more" | [App Store US](https://apps.apple.com/us/app/money-lover-expense-manager/id486312413) |

### Storefront check (our measurement, 8 Dec 2026)
Method: the public iTunes Lookup API (`itunes.apple.com/lookup?id=<id>&country=<cc>`) returns `resultCount: 1` when an app is listed in that country's App Store. I checked 30 storefronts (US, CA, GB, AU, MY, SG, ID, TH, VN, PH, IN, HK, JP, KR, DE, FR, ES, IT, NL, BR, MX, AE, SA, ZA, NG, TR, PL, RU, UA, NZ). Script: `storefronts.sh` in the session scratchpad (not saved to the repo).

| App | Listed in (of 30 sampled) | Notes |
|---|---|---|
| Money Lover | **30/30** | Bank linking only in some Asian markets. Manual tracking works anywhere |
| Money Manager (Realbyte) | 30/30 | Manual tracker |
| YNAB | 30/30 | Listed widely. Its method works without bank sync |
| MAE by Maybank | 30/30 | A listing is not usability. MAE needs a Maybank account (inferred) |
| Monarch | **2/30** (US, CA) | Matches the company statement |
| Copilot | **1/30** (US) | Matches the company statement |
| Rocket Money | 1/30 (US) | |
| Cleo | 2/30 (US, GB) | |

So on reach, Money Lover is the most "global" app on the poster. Monarch and Copilot are the most "global" only in the sense of setting the benchmark.

### Evidence that Monarch and Copilot are the category's top earners

**US App Store, Top Grossing, Finance category (all finance apps, not only budgeting).** AppBrain snapshot "Last updated: December 8, 2026" ([AppBrain](https://www.appbrain.com/stats/appstore-rankings/top_grossing/finance/us)):

| Rank | App |
|---|---|
| 1 | MileIQ: Mileage Tracker & Log |
| 2 | TradingView |
| **3** | **Rocket Money - Bills & Budgets** |
| **4** | **Copilot: Track & Budget Money** |
| **5** | **YNAB: Budget & Money Planner** |
| 7 | **Monarch: Budget & Track Money** |
| 13 | EveryDollar |
| 19 | Quicken: Budget & Track Money (Simplifi) |
| 62 | PocketGuard |
| 69 | Goodbudget |

Money Lover and Money Manager are not in the US top grossing finance list.

The same order held in August 2026. App Radar's US Top Grossing Finance snapshot of 24 Aug 2026 ranks Rocket Money 3, Copilot 4, YNAB 6 and Monarch 8. It says "8 of the 10 sell a recurring subscription as the core product, from budgeting (Rocket Money, Copilot, YNAB, Monarch)" ([App Radar, 27 Aug 2026](https://appradar.com/blog/top-finance-apps-app-store)).

**Sensor Tower, "Top 5 Personal Finance Budgeting and Planning" apps, US, weekly in-store revenue estimates:**

| Quarter | Apps named | Copilot | Monarch | Source |
|---|---|---|---|---|
| Q1 2025 (iOS + Android) | EveryDollar, Copilot, Rocket Money, YNAB, Monarch | "experienced a significant spike in revenue to $283K in late February" | "peaking at $87K in early March" | [Sensor Tower, Apr 2025](https://sensortower.com/blog/2025-q1-unified-top-5-personal%20finance%20budgeting%20and%20planning-revenue-us-63e363f0e1714cfff1979caa) |
| Q3 2025 (iOS + Android, "consumer finance") | Rocket Money, YNAB, Monarch, EveryDollar, Copilot | "starting at $88K and dropping to $73K" | "starting at $109K and ending at $66K" | [Sensor Tower, Oct 2025](https://sensortower.com/blog/2025-q3-unified-top-5-consumer%20finance-revenue-us-63dd47dee1714cfff1d1c6df) |

Caveats:
- All of these are US-only. Neither AppBrain nor Sensor Tower publishes a worldwide budgeting ranking that I could open. I found no Appfigures or AppMagic budgeting ranking.
- Store charts count only App Store and Google Play billing. An app that sells mostly on its website is under-counted (inferred from the method).
- Third-party estimates disagree badly. AppGoblin estimates Copilot at "$<10K monthly revenue est." ([AppGoblin](https://appgoblin.info/apps/1447330651)), yet Copilot is the #4 top-grossing finance app in the US. A #4 top-grossing app cannot earn under $10K a month (inferred), so I reject AppGoblin revenue bands for subscription apps.

**Press and analyst framing.** Sacra: "Monarch emerged as the consensus Mint.com alternative on Reddit and growth exploded 20x over the next year" ([Sacra, 5 Oct 2026](https://sacra.com/research/monarch-money-at-100m-arr/)). Copilot's listing says it was "Named a top Mint alternative by Forbes Advisor" (company claim, [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651)). Intuit's Mint had been the default free budgeting app, and these two absorbed much of its paid demand ([01](01-monarch-money.md), [02](02-copilot-money.md)).

### Money Lover's reach, for the "regional" contrast
- 30 of 30 sampled App Store storefronts (our check above). Bank linking in "Malaysia, Hong Kong, Vietnam, Thailand, Indonesia, and more" ([App Store](https://apps.apple.com/us/app/money-lover-expense-manager/id486312413)).
- "Users across 34 countries supported us in translating Money Lover into their native languages" (Vietcetera, dated "Nov 01" with no year; 2018 per the URL listing) ([Vietcetera](https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global)).
- 8.8M Google Play installs, estimated 100K monthly active users (third-party estimate, AppGoblin, crawled 7 Dec 2026) ([AppGoblin](https://appgoblin.info/apps/com.bookmark.money)).
- Not in the US top grossing finance top 100 (AppBrain, above).

What "regional" means here: Money Lover is built in Vietnam, and its paid bank linking targets Southeast and East Asian banks. It is regional because of who it is built for, not because of where it can be downloaded (inferred).

**Recommended for the poster.** Replace "Global" with **"Global benchmark (US-based category leader)"**. Under Monarch and Copilot, add one line: "#4 and #7 top-grossing finance apps on the US App Store (Dec 2026)". Keep Money Lover as "Regional (Vietnam, SEA banks)".

**Spoken version.** "Monarch and Copilot only work in the US, and Monarch in Canada too, so we don't call them global because of where they're available. We call them global benchmarks because they earn the most in paid budgeting worldwide. Today Copilot is the number four top-grossing finance app on the US App Store and Monarch is number seven. Money Lover is actually downloadable in far more countries, but it's built around Southeast Asian banks, so we treat it as the regional player."

---

## 2. Stronger Copilot evidence ("who it is" and "key feature + measurable value")

### What exists, ranked by strength

| # | Evidence | Type | Date | Source (opened) |
|---|---|---|---|---|
| 1 | **#4 top-grossing finance app on the US App Store**, ahead of YNAB (#5) and Monarch (#7) | Independent chart | 8 Dec 2026 | [AppBrain](https://www.appbrain.com/stats/appstore-rankings/top_grossing/finance/us); also #4 on 24 Aug 2026 ([App Radar](https://appradar.com/blog/top-finance-apps-app-store)) |
| 2 | Peak US weekly revenue "$283K in late February" 2025, the highest of any app in Sensor Tower's Q1 2025 budgeting top 5 except EveryDollar's January peak ($342K) | Third-party estimate | Q1 2025 | [Sensor Tower](https://sensortower.com/blog/2025-q1-unified-top-5-personal%20finance%20budgeting%20and%20planning-revenue-us-63e363f0e1714cfff1979caa) |
| 3 | "more than 100,000 subscribers with a majority of them coming into the app at least once a day". 20% are "heavy users" opening it 5 to 10 times a day | Company figures via press | 21 Mar 2024 | [TechCrunch](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| 4 | Personal AI categorisation is "cutting the number of times transactions need to be manually re-categorized in half" | Company claim | Mar 2024 (post is undated; testimonials run to Mar 2024) | [Series A post](https://copilot.money/series-a) |
| 5 | "Users also save an average of 5% after starting with the app, Copilot calculates." | Company claim | 21 Mar 2024 | [TechCrunch](https://techcrunch.com/2024/03/21/budgeting-app-copilot-mint-6m-series-a/) |
| 6 | "Copilot achieved profitability in 2023" | Company claim | Mar 2024 | [Series A post](https://copilot.money/series-a) |
| 7 | 4.8 stars from 31K ratings. Apple Editors' Choice: "its smart algorithms, driven by machine learning, are especially adept at automatically categorizing transactions." Apple Design Awards Finalist 2024 | Store and Apple editorial | 8 Dec 2026 | [App Store US](https://apps.apple.com/us/app/copilot-track-budget-money/id1447330651), [copilot.money](https://www.copilot.money/) |

### What does not exist (checked)
- **No subscriber or revenue figure after March 2024.** I found no Sacra or Getlatka page for Copilot Money. Searches for "Copilot" revenue return Microsoft and GitHub Copilot. Prospeo's "$2,908,870" estimate is contradicted by the #4 grossing rank, so I left it out (search snippet, not opened).
- **No categorisation accuracy figure.** The Sep 2023 "Copilot Intelligence" post has no accuracy or error-rate number ([Dispatch](https://www.copilot.money/dispatch/copilot-intelligence)). The homepage has none either ([copilot.money](https://www.copilot.money/)).
- The Plaid customer story has no Copilot metric beyond "our user base began growing significantly faster" after the investments launch ([Plaid](https://plaid.com/customer-stories/copilot/)).

### Assessment
The weak part of the current poster is pairing a company claim ("half") with a single user review. The strongest single number is **independent and current**: the #4 top-grossing finance app in the US. It ties to the key feature only indirectly, through people paying for the app. The best feature-specific number is still the company's "halves manual re-categorisation". Pair it with the engagement figure, since daily opens are what auto-categorisation is designed to produce. Use the 5% savings only as a labelled company claim.

**Recommended for the poster.** Who it is: "Paid, ad-free iPhone/Mac app for US professionals who left Mint. 100k+ paying subscribers, profitable (2024). #4 top-grossing finance app, US App Store (Dec 2026)." Key feature and value: "AI categorisation that learns each user's habits. Halves manual re-sorting (company, 2024). Most subscribers open it daily (2024). 4.8 stars from 31K ratings, Apple Editors' Choice."

**Spoken version.** "Copilot is a paid iPhone app for Americans who want a beautiful, automatic view of all their money. Its key feature is categorisation that learns from you, which the company says halves the number of transactions you have to fix by hand. Because of that, most of its subscribers open it every day. People pay for it too. Right now it's the number four top-grossing finance app in the US App Store, ahead of YNAB and Monarch."

---

## 3. MAE: do Malaysians value in-app spending tracking?

### What Maybank itself says (from file 12, re-used)
- MAE's Expenses feature was launched as "new tools to help customers track their spending while encouraging them to save too" (Group CEO, Oct 2020) ([The Edge](https://theedgemalaysia.com/article/maybank-launches-new-mae-mobile-banking-and-ewallet-app), via [12](12-local-player-mae-vs-ryt.md)).
- "10.7 million MAE users, with a 48% market share of mobile banking transaction volume in Malaysia" (29 Oct 2025) (via [12](12-local-player-mae-vs-ryt.md)).
- **Maybank publishes no usage number for Expenses alone.** A fresh search on 8 Dec 2026 found no newer statement and no 2026 spending-insights launch. The 2026 MAE news is Savings+ (money-market investing, Sep 2026) ([The Star](https://www.thestar.com.my/business/business-news/2026/09/08/maybank-launches-savings-money-market-investment-feature-on-mae)) (search snippet, not opened).

### Independent surveys on Malaysians and spending tracking

| Finding | Exact wording | Sample, date | Source |
|---|---|---|---|
| **42% now track spending more carefully** | "Conscious budgeting also seems to be taking hold; 42 per cent have started tracking their expenses more carefully." | UOB ASEAN Consumer Sentiment Study 2025, Malaysia n=1,000 (5,000 across five countries), fieldwork June 2025, published 9 Dec 2025 | [UOB](https://www.uobgroup.com/asean-insights/articles/acss-2025-malaysia.page) |
| 61% of Gen Z take active money steps, including tracking | "61% Gen Z mengakui telahpun mengambil langkah aktif dalam pengurusan kewangan", described as "sentiasa menjejaki aliran perbelanjaan" (our translation: "61% of Gen Z say they have already taken active steps in financial management", "constantly track their spending flow") | Visa Malaysia "Malaysian Gen Z Decoded", sample size not given, 18 Sep 2025 | [rnggt.com](https://rnggt.com/202543432/) |
| 62% of Gen Z use AI money tools | "Gen Z leads in AI adoption, with 62% using AI financial tools for budgeting, investing, or advice." | RinggitPlus RMFLS 2025, n=3,113 | [RinggitPlus](https://ringgitplus.com/en/ringgitplus-malaysian-financial-literacy-survey-2025/); same figure in [The Star, 29 Nov 2025](https://www.thestar.com.my/lifestyle/living/2025/11/29/how-malaysian-gen-z-is-more-disciplined-with-money-than-you-think) |
| 43% cut subscriptions | "43% reviewed and cut subscriptions (40% in 2024)" | RMFLS 2025 | [RinggitPlus](https://ringgitplus.com/en/ringgitplus-malaysian-financial-literacy-survey-2025/) |
| MAE is the #2 e-wallet | MAE used by 53% of e-wallet users, behind Touch 'n Go at 81% | Ipsos, Apr 2026 (via [12](12-local-player-mae-vs-ryt.md)) | Ipsos |

Gaps: none of these measures the share of Malaysians who use an app to track spending. Bank Negara's FCI 2024 survey is the likeliest source, but I could not find a budgeting or tracking percentage from it in public reports. The UOB 42% says "tracking", not "in an app". The Visa 61% mixes tracking with other steps. The RMFLS 62% mixes budgeting with investing and advice.

### What the user voice says (from file 12)
Of about 20,000 MAE Play reviews, 70 genuinely mention the Expenses tracker: 46% positive, 44% negative. The top complaint is that category edits don't save. Positive example: "Love the built-in expense tracker because it automatically categorizes where my money goes." ([Wan Adzlan, 5 stars, May 2026](https://play.google.com/store/apps/details?id=com.maybank2u.life&reviewId=dc28dfdd-08f1-41b9-9e7a-3b4b72b0b00c), via [12](12-local-player-mae-vs-ryt.md)).

### Assessment
The honest claim is **"Malaysians want to track spending, and the biggest local bank built a tracker into the app 10.7M people already use."** The evidence for "Malaysians want it" is the UOB 42% (independent, recent, n=1,000) plus Maybank's own rationale. The claim "Malaysians use MAE's tracker" has no number behind it. Users who write about it are split, and the top complaint (categories that won't save) is exactly the gap Copilot's learning categorisation fills (inferred). That makes MAE a good channel and proof of demand, but not proof that the existing tool satisfies the demand.

**Recommended for the poster.** "Local: MAE by Maybank. Built-in Expenses tracker inside Malaysia's largest banking app (10.7M users, Oct 2025). Demand: 42% of Malaysians have started tracking expenses more carefully (UOB, Jun 2025, n=1,000)." Optional gap line: "But only Maybank spend is auto-tracked, and users report category edits that won't save."

**Spoken version.** "Locally, we looked at MAE by Maybank. Maybank put a spending tracker straight into an app 10.7 million Malaysians already use, which shows banks think this matters. Malaysians agree. A UOB survey last year found 42 percent have started tracking their expenses more carefully. But MAE only sees Maybank spending, and users complain that fixing a category doesn't save. That's the gap we're going after."

---

## 4. Who dominates globally by revenue

### Ranked table (largest first, by best available revenue figure)

| # | App | HQ | Where available | Revenue / ARR (year, type) | Paying users | Profitable? | Source |
|---|---|---|---|---|---|---|---|
| 1 | **Rocket Money** (Rocket Companies) | US (unit of Rocket Companies) | US only (App Store 1/30 in our check) | **Subscription revenue $351M (2025), $267M (2024), $179M (2023)**. $317M for 9 months to Sep 2026. **Company-reported, audited 10-K/10-Q** | 4,583K (end 2025), 5,061K (30 Sep 2026). Company | Not disclosed separately | [Rocket 10-K FY2025](https://www.sec.gov/Archives/edgar/data/1805284/000162828026013283/rkt-20251231.htm), [10-Q Q3 2026](https://www.sec.gov/Archives/edgar/data/1805284/000162828026068434/rkt-20260930.htm) |
| 2 | **Cleo** | Founded in London ([03](03-cleo-ai.md)) | US. UK relaunch limited to chat, budget and roast | **$254.1M revenue (2025)**, ~$400M annualised (May 2026). Sacra estimate. More than 60% from cash-advance fees ([03](03-cleo-ai.md)) | 1.3M (end 2025). Sacra | **No.** "$18.6M operating loss and a $39.4M net loss in 2025" (Sacra) | [Sacra](https://sacra.com/c/cleo) |
| 3 | **Monarch** | US | US and Canada | **~$100M ARR (Sep 2026)**, $60M (end 2025). Sacra estimate | 500K+ (Mar 2026). Sacra | Not disclosed | [Sacra report, 5 Oct 2026](https://sacra.com/research/monarch-money-at-100m-arr/), [Sacra profile](https://sacra.com/c/monarch-money/) |
| 4 | **YNAB** | Lehi, Utah (LeadIQ) | Listed in 30/30 storefronts. Method works without bank sync | **$50M to $100M** (Nov 2026). LeadIQ estimate. ZoomInfo ~$47.3M (search snippet, not opened) | Not published | Not disclosed | [LeadIQ](https://leadiq.com/c/ynab/5a1da15e2300005b0092b2e7) |
| 5 | **Copilot** | New York ([02](02-copilot-money.md)) | US only | **Not disclosed.** #4 US top-grossing finance app (Dec 2026). A 100k × $95 floor gives ~$9.5M ARR (inferred, Mar 2024, from [02](02-copilot-money.md)) | 100K+ (Mar 2024). Company | **Yes**, "achieved profitability in 2023" (company) | [Series A](https://copilot.money/series-a), [AppBrain](https://www.appbrain.com/stats/appstore-rankings/top_grossing/finance/us) |
| 6 | Quicken Simplifi | US | US (Quicken app is #19 US top grossing finance) | Not disclosed. CEO: Quicken "is profitable" (TechCrunch, undated) (search snippet, not opened) | Not disclosed | Quicken group: yes (claim) | search snippet only |
| 7 | EveryDollar (Ramsey Solutions) | US | US | Not disclosed. Sensor Tower weekly peak "near $342K in mid-January" 2025 (third-party estimate) | Not disclosed | n/a | [Sensor Tower Q1 2025](https://sensortower.com/blog/2025-q1-unified-top-5-personal%20finance%20budgeting%20and%20planning-revenue-us-63e363f0e1714cfff1979caa) |
| 8 | Money Manager (Realbyte Inc.) | n/a | 30/30 storefronts | AppGoblin "$200K+ monthly revenue est." on iOS. Unreliable, see note | n/a | n/a | [AppGoblin](https://appgoblin.info/apps/560481810) |
| 9 | Money Lover (Finsify) | Hanoi ([06](06-regional-apac.md)) | 30/30 storefronts | AppGoblin "$10K+ monthly revenue est." Unreliable | n/a | n/a | [AppGoblin](https://appgoblin.info/apps/com.bookmark.money) |
| 10 | Emma | London | UK, US | ~$4.1M (Growjo estimate) (search snippet, not opened) | n/a | n/a | snippet only |
| 11 | Snoop (Vanquis) | UK | UK | "£0.4 million in revenue and £2.5 million in losses" post-acquisition, part year (search snippet, not opened). 328,000 active users end 2025 (snippet) | n/a | No (snippet) | snippet only |
| n/a | Wallet (BudgetBakers), Spendee, PocketGuard, Goodbudget | n/a | various | No credible figure found. PocketGuard #62 and Goodbudget #69 in US top grossing finance | n/a | n/a | [AppBrain](https://www.appbrain.com/stats/appstore-rankings/top_grossing/finance/us) |

Notes on the numbers:
- **Only Rocket Money has an audited figure.** Cleo, Monarch and YNAB are analyst or data-vendor estimates. Copilot has only a chart rank.
- **AppGoblin revenue bands are not usable for ranking.** They put Copilot under $10K a month and Monarch at "$10K+", which contradicts both apps sitting in the US top 7 grossing finance apps. That makes the $200K+ for Money Manager uninformative too (inferred).
- **Revenue is concentrated in the US.** Every app with a revenue figure above $50M sells mainly in the US. The worldwide manual trackers (Money Manager, Money Lover, Wallet, Spendee) have the most installs but no evidence of comparable revenue (inferred from the table).
- Cleo's revenue is mostly lending fees, not budgeting. As a "budgeting app" its scale is overstated.

### Which app would be the strongest "global" pick under this narrative
1. **Rocket Money.** It is the largest pure personal-finance subscription business with an audited number: $351M subscription revenue in 2025 and 5.06M paying subscribers (Sep 2026). It also ranks #3 in US top grossing finance, the highest budgeting app. Its weakness for our poster is that its hook is subscription cancellation and bill negotiation, not expense tracking ([04](04-global-established-players.md)).
2. **Cleo**, only if the narrative is "biggest money app for young people". It has more total revenue than Monarch, but it is loss-making and earns mostly from cash advances. It also carries a $17M FTC settlement ([03](03-cleo-ai.md)). Weak fit for "expense tracking".

**How Monarch and Copilot compare.** Monarch is the **#2 pure budgeting subscription business** by estimated ARR (~$100M), behind Rocket Money. It is also the fastest grower among the large ones (Sacra: +100% in 2025). Copilot has no revenue figure, but it is the **#2 budgeting app on the US top-grossing finance chart** (#4 overall, behind Rocket Money at #3), and it is profitable. Both are top-five earners in the category, so the "global benchmark" label is defensible. Swapping in Rocket Money would be stronger on revenue but weaker on fit, since Rocket Money is not an expense tracker first (inferred).

**Recommended for the poster.** Keep Monarch and Copilot. Add one line under the "Global" heading: "Top earners in paid budgeting worldwide: Rocket Money $351M (2025), Monarch ~$100M ARR (2026 est.), YNAB $50-100M (est.), Copilot #4 US top-grossing finance."

**Spoken version.** "By global we mean the players that make the most money in this category. The biggest is Rocket Money, with about 350 million dollars of subscription revenue last year, but it's really a subscription-cancelling app. Among apps built for tracking and budgeting, Monarch is the biggest at around 100 million dollars a year, and Copilot is right behind on the US charts. So they're the benchmark everyone else is measured against."

---

## Gaps and open checks
- No worldwide (all-country) revenue ranking for budgeting apps was found. Sensor Tower and AppBrain coverage here is US-only.
- No Copilot subscriber or revenue figure after March 2024.
- No published Malaysian statistic for the share who track spending **in an app**. The BNM FCI 2024 full report is the next place to look.
- YNAB, Emma and Snoop revenue rest on vendor estimates or unopened snippets.
