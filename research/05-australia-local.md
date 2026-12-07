# 05. Australia: the local landscape

Research date: 7 Dec 2026. Every number carries its date and a URL that was opened this session, unless marked "(search snippet)", which means the figure came from a search result summary and the page itself was not opened. "(inferred)" marks my own reasoning.

## TL;DR

- **The biggest local competitor is the bank app the user already has.** CommBank has 9.6M app customers, and 3.9M a month used its money management features (Jul to Oct 2026). Up has 1.2M customers (FY25), a 4.9 App Store rating from 64K ratings, and 4 in 5 new customers arrive by referral. Both are free and preinstalled.
- **Standalone free PFM apps in Australia have a graveyard.** Pocketbook had about 800K users and was not profitable, and Zip shut it in Aug 2022. Westpac bought MoneyBrilliant and shut it in Dec 2022. ASIC's Track My Spend is gone. The survivors make money from something other than budgeting: WeMoney from loan comparison and a Pro tier, Frollo from B2B open banking for brokers, PocketSmith from subscriptions.
- **The best-known global apps do not work here.** Monarch is US and Canada only. Copilot is US only. YNAB Direct Import excludes Australia. Cleo has no Australian launch. PocketSmith (NZ-founded) is the only polished global-grade tool with Australian bank feeds, and Australia is its largest market (100K active users, May 2026).
- **Open banking (CDR) works but is still small and friction-heavy.** About 1.2M active users (May 2026) and 1.35M active authorisations (Jun 2026) sit against roughly 20M banked adults. Consent lapses every 12 months, some lenders were out of scope until Nov 2026, and feed quality varies by bank. A new app should go in as a CDR Representative under an intermediary (Fiskil, Basiq, Frollo), not seek its own accreditation.

## 1. Neobank and big-four built-in tools (the default competitor)

| Player | Budgeting features | Scale and evidence | Source |
|---|---|---|---|
| **Up** (Bendigo and Adelaide Bank) | Savers (up to 50 goals), Round Ups, Pay Splitting, **Maybuy** (save toward an item as "a smarter alternative to 'buy now, pay later'"), Trackers, Insights, Upcoming (bill prediction), Pay Day, Spendable Balance, Covers and Forwards, 2Up (shared money) | 1.2M customers, up 29% in FY25, "the lion's share" from referrals. Deposits up 34% to $2.8bn (25 Aug 2025). 1M customers on 22 Nov 2024, with "4 in 5" joining through a recommendation. Over 85% of customers were Gen Z or Millennial (Jun 2019, the latest split found). App Store AU: 4.9 from 64K ratings, #18 Finance | [The Nightly](https://thenightly.com.au/business/markets/its-up-up-and-away-for-bendigo-banks-youth-focused-digital-bank-c-19794307), [Up blog 1M](https://up.com.au/blog/1-million-upsiders/), [Up blog 2019](https://up.com.au/blog/the-future-of-banking-is-looking-up), [Savers page](https://up.com.au/features/savers), [Spending page](https://up.com.au/features/budget-trackers), [App Store](https://apps.apple.com/au/app/id1350717115) |
| **CommBank** | Spend Tracker (auto-categorises every card transaction), **Bill Sense** (predicts bills and subscriptions "up to 12 months in advance"), category budgets seeded from the last 3 months' average spend, Goal Tracker, Money Insights (rebuilt Jul 2026). CommBank Companion (AI) is "now in testing" | 9.6M app customers, 14.3M uses a day. Average of 3.9M customers a month used money management features, including ~1.3M aged 18 to 29 (Jul to Oct 2026). In Jun 2025: 8.8M active app users, ~3M monthly money-management users, and 18 to 25s used the tools "65 per cent more than any other generation". Users were "65 per cent more likely to have saved more in the last six months". "Bill Sense is the most used feature by Baby Boomers" | [CBA Nov 2026](https://www.commbank.com.au/articles/newsroom/2026/11/inside-australias-top-banking-app.html), [CBA Jun 2025](https://www.commbank.com.au/articles/newsroom/2025/06/commbank-money-management-tools.html), [Bill Sense page](https://www.commbank.com.au/digital-banking/bill-sense.html) (search snippet) |
| **ANZ Plus** | Spend categories, upcoming-expense predictions, recategorisation in Spend Summary | No usage numbers found | [ANZ Plus everyday account](https://www.anz.com.au/plus/accounts/everyday-transaction/) (search snippet) |
| **Westpac** | Absorbed MoneyBrilliant into its app: Budget Planner, spend categories, insights | MoneyBrilliant shut 16 Dec 2022 | [Savings.com.au](https://savings.com.au/news/westpac-axes-budgeting-app-moneybrilliant) |
| **ING** | Round-ups into savings, Pocket Perks cashback. Spending analysis rated weaker than Up's by Finder | No numbers. An undated App Store review asks for spending categories | [Finder Up vs ING](https://finder.com.au/up-vs-ing) (search snippet) |
| **Macquarie** | Budgets by category and subcategory under Insights | No numbers | [Macquarie help](https://macquarie.com.au/help/personal/accessing-online-and-mobile-banking/customise-your-online-banking/set-up-a-budget.html) (search snippet) |

**Correction to the brief.** Up's feature is "Maybuy", not "Maybe", and it is a saving feature. "Covers" is a separate feature that moves money between Spending and Savers.

**What this means.** Bank tools are free, preinstalled, and good at one thing: the bank's own accounts. They cannot see a user's other bank, credit card, or BNPL accounts (inferred from the product pages above, which describe only the bank's own accounts). Up is the brand young Australians love. Its weakness is its main budgeting pitch: one review site says Up works best "when you actually bank with Up" ([search snippet roundup](https://manofmany.com/culture/advice/best-budgeting-apps-australia)).

## 2. Standalone Australian PFM apps

| Player | Model | Key numbers (dated) | Source |
|---|---|---|---|
| **Frollo** (owned by NextGen since 2020) | Free consumer app, no ads, no subscriptions. Revenue from B2B open banking (brokers, lenders) | 145K+ consumers in the app (Jun 2025). NextGen ecosystem has 1,347,328 active CDR authorisations (Jun 2026), 4.48bn API calls in FY25-26 (up 125%), and 234% growth in loan applications using open banking data. App Store AU 3.8 from 1.1K ratings | [Broker Daily](https://www.brokerdaily.au/technology/20536-frollo-s-new-open-banking-tool-cuts-hours-off-loan-applications), [Frollo State of Open Banking](https://frollo.com.au/the-state-of-open-banking/), [App Store](https://apps.apple.com/au/app/frollo-feel-good-about-money/id1179563005) |
| **WeMoney** | Free app plus Pro ($9.99/mo, $98.99/yr). Debt consolidation offers, credit score, budgeting via CDR. Aimed at young working Australians | 1M+ downloads, "Australia's largest social finance community" (c. Apr 2025). Around 8% of downloads are monthly users (search snippet). A$12M Series A, Apr 2025, led by Lance East Office, with Mastercard involved. App Store AU 4.5 from 5.5K ratings. Trustpilot 3.2 from 25 reviews (search snippet) | [WeMoney letter](https://www.wemoney.com.au/letter-to-builders), [App Store](https://apps.apple.com/au/app/id1524236901), [FinTech Australia](https://www.fintechaustralia.org.au/community-news/wemoney-australian-open-banking-fintech-secures12m-series-a-backed-by-lance-east-office-mastercard) (search snippet) |
| **PocketSmith** (NZ-founded, AU largest market) | Subscription: Free, Foundation, Flourish, Fortune. Expired 30%-off AU annual deal priced them at A$83.97, A$139.97, A$223.97 (search snippet). Calendar forecasting is the differentiator | 100K active Australian users, up 25% in a year. 370K+ customers across 190 countries (4 May 2026). AU feeds via Basiq (feeds created before Aug 2026) and Mastercard (after) | [IT Brief](https://itbrief.com.au/story/pocketsmith-launches-open-banking-hub-for-australians), [PocketSmith help](https://learn.pocketsmith.com/article/1367-about-basiq-our-australian-cdr-data-provider) |
| **Raiz** (ASX: RZI) | Round-up micro-investing. Australian cousin of the Acorns model (my framing, not re-verified) | 351,362 active (fee-paying) customers at 30 Jun 2026, up 6.7%. FUM $2.32bn. FY26 revenue $29.2m, up 21.4%. Underlying EBITDA ~$5.5m (27 Aug 2026) | [ASX FY26](https://bulletin.webull.com/qbd/announcement/20260827/499500830/c51f332d180d61d9ef00da3608b236b1.pdf) (search snippet), [FY25 Annual Report](https://investorpa.com/announcement/179727/) (search snippet) |
| **Spriggy** | Kids' pocket-money app plus prepaid card. Parents pay a subscription. Spriggy Schools, Spriggy Invest | 130K+ families a month (about 4% of Australian families), ~650K users. A$35M Series B led by NAB Ventures. Undated, likely 2021 to 2022 | [SmartCompany](https://www.smartcompany.com.au/startupsmart/news/spriggy-35-million-financial-literacy-kids/) (search snippet) |
| **Beem** (eftpos / AP+) | Free P2P payments and bill splitting, not PFM | 3M+ downloads (Nov 2025, Beem's own site). AP+ announced a handover to Bolt Group | [Beem about](https://beem.com.au/about) (search snippet) |
| **Pearler** | Long-term auto-investing (ASX/US ETFs), Pearler Super launched 2025 | $2.5bn community milestone. 51% of investors are women (Sep 2025) | [Pearler](https://pearler.com/learn/read/how-the-pearler-community-reached-dollar2-5-billion-and-why-that-matters) (search snippet) |

Beem and Pearler are adjacent, not direct, competitors to an expense tracker.

### The graveyard: why standalone PFM died in Australia

| App | What happened | Why |
|---|---|---|
| **Pocketbook** (Sydney, 2012, founders Bosco Tan and Alvin Singh) | Zip bought it for A$7.5M in Sep 2016. Closed 5 Aug 2022. User data deleted | Zip said it would "reprioritise resources and focus on delivering sustainable profitability in our core ANZ market." The app had about 800K users "but was not profitable". Zip shares were down more than 93% in a year, and it posted a $172.7M H1 loss ([ChannelNews, 11 Jul 2022](https://www.channelnews.com.au/zip-shuts-down-7-5m-pocketbook-app/), [Startup Daily](https://www.startupdaily.net/topic/fintech/zip-owned-money-management-app-pocketbook-is-shutting-down/)) |
| **MoneyBrilliant** | AMP sold it to Westpac in Jan 2022. Westpac shut it on 16 Dec 2022 | Westpac "focuses on budgeting features in its native app" ([Savings.com.au](https://savings.com.au/news/westpac-axes-budgeting-app-moneybrilliant)) |
| **ASIC Track My Spend** | No longer available or updated | (search snippet, [Finder](https://www.finder.com.au/budgeting/top-apps-save-money)) |

**Lesson for the slide.** Pocketbook had 800K users and still died because free budgeting alone did not pay, and the parent had other priorities. Incumbents buy these apps and fold them into the bank app. A new entrant needs a revenue line from day one (inferred from the two cases above).

## 3. Consumer Data Right (open banking)

### Status and adoption

| Metric | Value | Date | Source |
|---|---|---|---|
| Ecosystem size | 101 data holders, **39 ADRs**, 160 CDR representatives | Mar 2025 | [Treasury paper](https://treasury.gov.au/sites/default/files/2025-10/p2025-706894-kelly.pdf) |
| Consumers using CDR | 226,000, with 300,000+ ongoing data sharing arrangements | "mid-October", most likely 2024 (inferred, paper dated 15 Mar 2025) | Treasury paper |
| Consumers using CDR | 530,000+ (up 135%), 582M data requests | H2 2024 | [ACCC NAB release](https://www.accc.gov.au/media-release/national-australia-bank-pays-751200-in-penalties-for-alleged-breaches-of-consumer-data-right-rules) (search snippet) |
| Consumers using CDR | 800,000+ (up 50%) | Jan to Jul 2025 | [Savings.com.au citing ACCC](https://www.savings.com.au/savings-accounts/open-banking-in-australia-explained) |
| Active users | 1.2M (official dashboard) | May 2026 | [Open Banking Expo](https://www.openbankingexpo.com/news/australia-opens-the-next-chapter-of-consumer-data-rights/) |
| Share of bank customers | 0.31%. More than 50% of arrangements lapsed or were discontinued | End 2023 | [iTnews / ABA](https://www.itnews.com.au/news/only-031-percent-of-bank-customers-using-cdr-aba-609397) |
| Bank spend on CDR | $1.5bn since 2018. The largest banks spent "well over $100 million" each | 2024 / Dec 2023 | iTnews, [Treasury compliance cost review](https://treasury.gov.au/sites/default/files/2024-08/p2024-512569-report.pdf) |
| Non-bank lenders | Phasing in from 9 Nov 2026 | Nov 2026 | [Treasury minister release](https://ministers.treasury.gov.au/ministers/daniel-mulino-2025/media-releases/non-bank-lenders-begin-sharing-consumer-data-right) (search snippet) |

The adoption counts use different measures (consumers in a period, arrangements, active users), so they are not one series.

### Why it has been slow

- **Treasury's own words.** "Uptake and usage has been slow to date, and experience has demonstrated significant complexity in its implementation." CDR-focused fintechs "have struggled to continue to raise capital" ([Treasury paper](https://treasury.gov.au/sites/default/files/2025-10/p2025-706894-kelly.pdf)).
- **Data restrictions.** The data minimisation rule means "data cannot be collected via the CDR for secondary purposes without obtaining a separate consent", which "prevents common practices like product development and data analytics" (Treasury paper).
- **Compliance cost.** Information security obligations "can act as a barrier to entry or encourage the use of other means of accessing personal data" (Treasury paper). Mid-tier banks carry disproportionate costs (ABA via iTnews).
- **Screen scraping is easier.** Dr Ian Oppermann said screen scraping "can still be easier" than complying with the CDR Rules, and CDR is still read-only (May 2026, [Open Banking Expo](https://www.openbankingexpo.com/news/australia-opens-the-next-chapter-of-consumer-data-rights/)). Treasury consulted on a screen-scraping ban in 2023. I found no ban in force.
- **Data quality, from a PFM operator.** PocketSmith's CTO (Sep 2023) reported these issues ([PocketSmith blog](https://www.pocketsmith.com/blog/from-the-trenches-one-year-retrospective-on-cdr-open-banking-in-australia)):
  - Consent "isn't enduring" and lapses every 12 months, and re-consent is "unreliable with some banks".
  - "IDs would be missing or would change" and "the data would change between one sync and the next".
  - Staff at seven banks told customers "no third party data sharing exists".
  - Super cannot be connected via CDR.

### What it means for a new expense app

| Route | What you need | Fit for a student startup |
|---|---|---|
| Unrestricted ADR | ACCC accreditation, an ASAE 3150 or SOC 2 information security assurance report every 2 years, insurance, dispute resolution, conformance testing ([RSM](https://www.rsm.global/australia/insights/definitive-guide-cdr-access)). Penalties up to the greatest of $10M, 3x the benefit, or 10% of turnover. I found no public dollar figure for accreditation cost | No. Too slow and costly (inferred) |
| Sponsored affiliate | A self-assessment instead of an external audit, plus a sponsor contract | Possible later |
| **CDR Representative** | No accreditation. Operates under an unrestricted ADR principal (for example, Fiskil holds accreditation for Lucie Money). The principal is fully liable. ACCC notified within 30 days | **Yes. The realistic path** ([RSM](https://www.rsm.global/australia/insights/definitive-guide-cdr-access), [Fiskil / Lucie Money](https://itbrief.com.au/story/lucie-money-taps-fiskil-for-open-banking-data-feed) (search snippet)) |

- **Intermediaries.** The main ones are Basiq (ADRBNK000208), Fiskil (200+ AU/NZ institutions, per search snippet), Frollo CDR Gateway, and Mastercard. None publishes startup pricing. Basiq's page says it offers "commercial options that enable startups to get accredited" (search snippet, [basiq.io/pricing](https://basiq.io/pricing)).
- **Intermediary risk is real.** On 30 Jun 2026 the CDR Accreditor imposed conditions on Basiq's accreditation "requiring further information security assurances" (search snippet, [CDR notice](https://www.cdr.gov.au/sites/default/files/2026-07/Basiq%20Pty%20Ltd%20accreditation%20conditions%20notice.pdf)). In Aug 2026 PocketSmith moved new feeds to Mastercard. Basiq also caused an AU CDR feed outage for PocketSmith on 29 Nov 2024 (search snippet, [isdown](https://isdown.app/status/pocketsmith/incidents/334953-unexpected-outage-of-australian-cdr-feeds)). Design for a swappable provider.
- **Coverage gaps.** Non-bank lenders such as Amex were out of scope ([PocketSmith help](https://learn.pocketsmith.com/article/1367-about-basiq-our-australian-cdr-data-provider)), and are being phased in from Nov 2026. Macquarie and HSBC open banking feeds "have had frequent problems" (search snippet, PocketSmith help).

## 4. Do global apps work with Australian banks?

| App | AU bank sync? | Evidence |
|---|---|---|
| Monarch | **No.** "currently only available in the US and Canada" | [Monarch FAQ](https://help.monarch.com/hc/en-us/articles/19985735202068-Monarch-FAQs) (search snippet) |
| Copilot | **No.** "only supports US-based financial institutions" | [Copilot FAQ](https://www.copilot.money/faq) (search snippet) |
| YNAB | **No Direct Import.** "We also don't support institutions outside of the US, Canada, the UK, and select European countries." AU users rely on file import or third-party bridges (Budget Feeder) | [YNAB support](https://support.ynab.com/en_us/my-bank-isnt-listed-HJivlLavle.md) |
| Cleo | **No AU launch found.** Australia was named as a possible market in an older TechCrunch report. Cleo relaunched in the UK in Feb 2026 | search snippets ([TechCrunch](https://techcrunch.com/2018/03/20/cleo-across-the-pond), [PR Newswire](https://tools.prnewswire.com/en-us/live/20823/release/20260205EN78984)) |
| EveryDollar | No. Its provider "is no longer supporting Australian banks due to Australian governmental restrictions" | [EveryDollar help](https://everydollar.help.ramseysolutions.com/hc/en-us/articles/24461458549005) (search snippet) |
| PocketSmith | **Yes**, via CDR (Basiq, then Mastercard) | [PocketSmith help](https://learn.pocketsmith.com/article/1367-about-basiq-our-australian-cdr-data-provider) |

**Implication.** The Monarch and Copilot experience that US Reddit raves about is unavailable to Australians. The likely reason is that Plaid-style aggregation does not cover Australia, and CDR accreditation is a local, separate build (inferred).

## 5. User voice (Australia)

Direct Reddit access was blocked in this session, so r/AusFinance and r/fiaustralia threads could not be quoted from source. The voices below come from OzBargain, the AU App Store and Trustpilot. Treat the Reddit gap as open.

**Why people liked standalone apps**
- "I've signed up to Frollo and it's amazing, great app interface and it was the first to utilise Open Banking to pull data." sghetti, 8 Jul 2022 ([OzBargain](https://www.ozbargain.com.au/node/678481))
- "This app has provided me with an excellent high level view of all accounts in one place." WeMoney review, Jul 2024 ([App Store](https://apps.apple.com/au/app/id1524236901))
- "You can even enable round ups to the nearest dollar on a saver." Up review, May 2024 ([App Store](https://apps.apple.com/au/app/id1350717115))
- "the save $1000 challenge is fun and has been an easy way to save up a chunk of money." Up review, Aug 2022 (same)

**Why people churn or refuse**
- **Won't pay.** "I'm too cheap to pay a monthly fee for a service like this but if I had to choose, I'd choose PocketSmith." soan papdi, Jan 2022 ([OzBargain](https://www.ozbargain.com.au/node/678481)). "Only thing that could make it even better would be to make the pro version free." WeMoney review, Sep 2024 ([App Store](https://apps.apple.com/au/app/id1524236901))
- **Data distrust.** "don't want to pay a fee for it knowing I will be the data they are selling." knobbs, Jan 2022 (OzBargain 678481). "What's the point of this?" on handing banking logins to an aggregator. brendanm, Oct 2022 ([OzBargain](https://ozbargain.com.au/node/732611))
- **Lock-in and no export.** "you can't extract your own data so it's not useful for me unfortunately." knobbs on Frollo, Jul 2022. "If Frollo had a web interface like pocketbook does that would allow me to capture my data." tardis3, Jul 2022 (OzBargain 678481)
- **Broken connections.** "I also have to relink my AMEX credit card almost daily, which becomes quite frustrating." Frollo review. "Frollo required me to unlink and relink the accounts. On doing so, I lost ALL that work." Frollo review, Dec 2023 ([App Store](https://apps.apple.com/au/app/frollo-feel-good-about-money/id1179563005)). Pocketbook was "going down the toilet in terms of actually pulling all transactions." knobbs, Jan 2022
- **Paywalled basics.** "the free version will only give you total dollar values of budgets." WeMoney review, Jul 2024
- **Closures hurt trust.** "Pocketbook closed 4 August - now this?" KevinFine, Oct 2022, on MoneyBrilliant's closure (OzBargain 732611)
- **Fallback to spreadsheets.** One commenter suggests using "Excel or Google Sheets with exported transactions" instead of sharing credentials (soan papdi, OzBargain 732611). An r/fiaustralia poster wanted one place to track savings, investments and debt without a manual spreadsheet. The reply was a monthly spreadsheet (search snippet, thread not opened).
- **Bank-app pain is about the bank, not budgeting.** Up's top complaints are account closures and repeated verification: "I've also had to verify myself multiple times." May 2025 ([App Store](https://apps.apple.com/au/app/id1350717115))

## 6. Recommendation for the slide's "local" slot

| Candidate | Why pick it | Why not |
|---|---|---|
| **Up** (strongest evidence) | Measurable: 1.2M customers (FY25, +29%), 80% referral-led, 4.9 from 64K ratings, 85%+ Gen Z/Millennial (2019). Clear key feature: Savers, Round Ups and Trackers built into the account | It is a bank (Bendigo-owned), not a startup expense app |
| **WeMoney** (best startup fit) | Young Australians, CDR-based, A$12M Series A (Apr 2025), 1M+ downloads, clear monetisation (lending offers plus Pro) | Engagement is thin (~8% monthly, search snippet) |
| **Frollo** | The original CDR PFM, free, with a clear B2B2C model via NextGen | Small consumer base (145K, Jun 2025). 3.8 rating |

Suggested framing: global = Monarch or YNAB, regional = PocketSmith (NZ/AU), local = WeMoney or Up. Use Pocketbook as the cautionary data point: 800K users, unprofitable, shut (inferred).

## 7. Gaps and opportunities

1. **Cross-bank view for people who love their bank app.** Bank tools only see their own accounts. Young Australians commonly hold Up plus a big-four account plus BNPL (inferred). A tracker that unifies them with Up-grade design has no strong local owner. Frollo is rated 3.8, WeMoney leans toward debt and lending, and PocketSmith is built for power users.
2. **Global-grade UX is absent.** Monarch, Copilot, YNAB sync and Cleo do not serve Australia. The space between Up's polish and PocketSmith's spreadsheet feel is empty.
3. **Survive the re-consent cliff.** CDR consent lapses every 12 months and re-consent is unreliable. An app that makes re-linking painless, keeps user categorisations across relinks (Frollo's lost-work complaint), and degrades gracefully (CSV or manual entry fallback) fixes the most common churn trigger.
4. **Trust as a feature.** Users fear data selling and lock-in. Full export, a web view, a no-data-resale promise, and a published shutdown and export policy answer the Pocketbook and MoneyBrilliant trauma directly.
5. **A business model that is not lending referrals.** The free-plus-ads-or-referrals model failed (Pocketbook) or tilts the product toward loans (WeMoney). A low-price subscription with a generous free tier, or a student or household plan, is untested at scale locally (inferred).
6. **Shared and household budgeting across banks.** 2Up works only inside Up. One OzBargain user said Frollo could not consolidate two accounts from the same provider (OzBargain 732611).
7. **Technical entry route.** Launch as a CDR Representative under Fiskil, Basiq, Frollo or Mastercard. Keep the data provider behind an interface, given Basiq's 2026 conditions and PocketSmith's provider switch. Non-bank lenders entering CDR from Nov 2026 will widen coverage (Amex, BNPL-adjacent lenders) and give a new entrant fresh data that incumbents' apps do not show.

## Open items not verified this session

- Direct r/AusFinance and r/fiaustralia quotes. Reddit fetch was blocked.
- Current Spriggy user numbers. The latest found are undated.
- Dollar cost of unrestricted ADR accreditation. No public figure found.
- Intermediary pricing for Fiskil and Basiq. Neither publishes it.
- Whether Copilot or Monarch have announced any AU roadmap. None found.
