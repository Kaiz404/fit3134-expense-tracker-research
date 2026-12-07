# 10. The new wave: AI-native finance assistants, adjacent tools, and where PFM money is moving (2023-2026)

Research date: 7 Dec 2026. Every URL below was opened during research unless marked "(search snippet only)". Inferences are marked "(inferred)". Reddit could not be fetched by the research tooling, so user voice comes from App Store listings, Product Hunt and Hacker News instead.

## TL;DR

- **Distribution has moved to the general-purpose AI assistants.** ChatGPT launched a Plaid-powered "Finances" experience on 15 May 2026 and says 200M+ users already ask it finance questions every month. Gemini can read Google Wallet as of Nov 2026. Claude got its first personal-finance connector (Era) in May 2026. Standalone PFM apps now ship MCP connectors so they can feed those assistants (Copilot, Monarch, Tiller, Kubera).
- **The money is in a few winners plus acqui-hires.** Monarch raised $75M (May 2025). Cleo hit an estimated $254M revenue in 2025. Range raised $60M (Nov 2025). OpenAI bought Roi (Oct 2025) and Hiro (Apr 2026) and shut both apps down within a week.
- **Most of the revenue comes from something other than budgeting.** Cleo makes about 62% of revenue from cash-advance fees. Rocket Money charges for bill negotiation and cancellation. Range and Origin sell advice. Pure trackers that survive are small and bootstrapped (Lunch Money, 14k+ paying members) or open source (Actual, 30.7k GitHub stars).
- **The main user complaints are still bank-sync reliability, subscription price and privacy.** AI does not fix any of them.
- **The Australian gap.** FinanceKit is US/UK only. The big AI assistant finance features are US only. Australia's dedicated PFM apps have a history of closures (Pocketbook 2022, MoneyBrilliant 2022). That leaves room for an AU-specific, privacy-first, low-friction capture product.

---

## 1. AI-native assistants and advisors

### Origin (US): "first SEC-regulated AI financial advisor"
| Item | Evidence |
|---|---|
| What's new | Launched AI Advisor on 9 Sep 2025 as part of seven products (AI Advisor, Instant Insights, Daily Market Briefs, Weekly Recap, Investment Analysis, Market Watch, Forecasting). It uses a multi-agent setup that pairs LLMs (Claude 4.1 Opus, GPT, Gemini 2.5 Flash, Perplexity) with deterministic math engines and runs a compliance check against "100+ fiduciary, privacy, and accuracy standards". [Origin blog](https://useorigin.com/resources/blog/introducing-the-first-sec-regulated-ai-financial-advisor) |
| Claim | Scored "an average of 96.5%" on sample CFP exams against a human CFP average of about 79%. The figures are self-reported, and Origin's own disclaimer says they may not represent client results. [Origin blog](https://useorigin.com/resources/blog/introducing-the-first-sec-regulated-ai-financial-advisor) |
| Regulation | The SEC registration is held by the subsidiary Origin Investment Advisory LLC, not by the AI itself. [Origin blog disclosures](https://useorigin.com/resources/blog/introducing-the-first-sec-regulated-ai-financial-advisor) |
| Price | $1 for the first year, then $99/yr. A human comprehensive plan typically costs $2,500-3,000/yr. [InvestmentNews](https://www.investmentnews.com/advisor-tech/origin-debuts-low-fee-ai-robo-planner-that-still-wont-threaten-human-advisors/264739) |
| Funding | $56M Series B at a $400M valuation (Aug 2021), when it was an employee-benefit financial wellness product. No disclosed 2024-26 round. (search snippet only: [BuiltIn](https://builtin.com/articles/origin-raises-56m-series-b-400m-valuation-financial-planning-hiring)) |
| Traction | iOS rating 4.6 from 4.1K ratings (Dec 2026). [App Store](https://apps.apple.com/app/id1637693312) |
| Reception | "I'm saving so much more money using this app it's ridiculous." (Eric McD., 26 Sep 2025). "at present I can't yet recommend Origin as a replacement for Empower." (Nexxinus, 13 Oct 2025). [App Store](https://apps.apple.com/app/id1637693312) |
| Skeptic view | InvestmentNews argues Origin has the same customer-acquisition-cost problem that caused a "death spiral from which most of the first generation of robo advisors didn't recover", and that it must stay cheaper than Netflix or raise its fees "3X, 5X, or 10X". [InvestmentNews](https://www.investmentnews.com/advisor-tech/origin-debuts-low-fee-ai-robo-planner-that-still-wont-threaten-human-advisors/264739) |

### Range (US): AI plus human flat-fee wealth management
- **New:** Range sells flat-fee planning with no AUM fee for "mass affluent" households. Its AI advisor "Rai" launched in 2025 and Range says it cut messages to human advisors by 50%. [Range](https://www.range.com/blog/range-raises-60m)
- **Traction (25 Nov 2025):** $60M Series C led by Scale Venture Partners, with more than $100M raised in total. 5,000+ HNW customers, $400M AUM, $9.5B AUA. [Range](https://www.range.com/blog/range-raises-60m)
- **Price:** $2,400-$8,955/yr by tier (search snippet only, via Sacra). [Sacra](https://sacra.com/research/range)
- **Relevance:** Range targets households far richer than students. It shows that AI is being used to cut the cost of serving people who are already paying, more than to create new demand (inferred).

### Cleo (UK-born, US revenue): AI money coach with a sharp personality
| Metric | Value | Source |
|---|---|---|
| Revenue 2025 | $254.1M, up 87% from $135.7M in 2024 (Sacra estimate) | [Sacra](https://sacra.com/c/cleo) |
| Run-rate | $333M at end-2025, about $400M in May 2026 (Sacra estimate) | [Sacra](https://sacra.com/c/cleo) |
| Paying subs | 1.3M at end-2025, up 75% YoY. MAU 1.5M | [Sacra](https://sacra.com/c/cleo) |
| Revenue mix 2025 | Cash-advance express fees 61.7%, subscriptions 35.3%, interchange/marketplace 3.0%. 100% US | [Sacra](https://sacra.com/c/cleo) |
| Funding | Series C $80M at $500M valuation (Jun 2022). $38.8M convertible notes (Mar 2025). Warehouse debt $200M (Apr 2026) | [Sacra](https://sacra.com/c/cleo) |
| Product | Cleo 3.0 (29 Jul 2025) added voice, long-term memory and o3 reasoning. Cleo claims engagement is 20x that of banking apps | [The Next Web](https://thenextweb.com/news/cleo-launches-ai-money-coach-fix-spending-habits) |
| Rating | iOS 4.7 from 273K ratings | [App Store](https://apps.apple.com/us/app/id1447274646) |
| Regulatory | $17M FTC settlement on 27 Mar 2025 over deceptive cash-advance promises and hard-to-cancel subscriptions. Cleo denied wrongdoing | (search snippet only: [FTC](https://www.ftc.gov/news-events/news/press-releases/2025/03/cash-advance-company-cleo-ai-agrees-pay-17-million-result-ftc-lawsuit-charging-it-deceives-consumers)) |

- **Love:** "Cleo is an innovative financial assistant app" (Cleo Lover 69, 16 Aug 2024). [App Store](https://apps.apple.com/us/app/id1447274646)
- **Lesson:** The chat personality drives acquisition, but short-term credit pays the bills. Users who cannot get an advance, or cannot cancel, are the main source of complaints (FTC case above).

### Fina (fina.money): flexible workspace for founder finances
- **New:** Positioned as "The Infinite Workspace for Founder Finances". It combines personal and multiple business finances, uses template-based dashboards, and has AI chat. [Product Hunt](https://www.producthunt.com/products/fina/reviews)
- **Traction:** Only small numbers are visible, a 4.8/5 rating from 19 Product Hunt reviews. No funding disclosed. [Product Hunt](https://www.producthunt.com/products/fina/reviews)
- **Reception:** "it's now as simple as hitting refresh. I love it!" (Kevin Souls). Churn risk is "Most of the problems I have with it are caused by Plaid (which is terrible)" (Jeff Eddy). [Product Hunt](https://www.producthunt.com/products/fina/reviews)
- **Note:** A separate small iOS app, "Fina: Money Manager & Budget", logs spending by voice, text or receipt photo with AI parsing. It has 1 rating. Its Pro tier costs $2.99-4.99/mo. [App Store](https://apps.apple.com/us/app/id6761033056)

### Incumbents bolting on AI assistants
| Product | What shipped | Date | Price / access | Source |
|---|---|---|---|---|
| **Monarch** | In-app Assistant with tappable links, plus an MCP Connector to Claude/ChatGPT in Settings | 2025-26 | $14.99/mo up to $199.99/yr Plus | [App Store](https://apps.apple.com/us/app/id1459319842) |
| **Copilot Money** | MCP beta (read-only, tested with Claude, ChatGPT, Codex CLI) and web app (Dec 2025). Proactive "Money Assistant" beta that "checks for approval before making any edits" (16 Apr 2026) | Dec 2025 / Apr 2026 | $18/mo or $109/yr | [Copilot](https://www.copilot.money/dispatch/beta-introducing-your-money-assistant), [App Store](https://apps.apple.com/us/app/id1447330651) |
| **Rocket Money** | "Rowan", an agent that works over RCS text. It recategorises, tracks trials, starts cancellations and bill negotiations, and contacts companies for refunds. Built on Anthropic models (search snippet only) | Aug 2026 | Premium+ only. US, RCS carriers only | [Rocket Money help](https://help.rocketmoney.com/en/articles/16760933-what-is-rowan) |
| **Quicken Simplifi** | "Quicken AI Chat" answers questions on Simplifi data and creates goals, transactions and rules on request. Not available in shared spaces | Article dated 2 Sep 2026 | Simplifi Basic subscribers | [Simplifi support](https://support.simplifi.quicken.com/en/articles/13343650-using-quicken-ai-chat) |
| **Tiller** | AutoCat "AI Suggest" (opt-in, Sheets first). Beta MCP server for Claude, with ChatGPT "soon" | 2026 | $99/yr | [Tiller](https://tiller.com/tiller-ai-data-layer/) |
| **Kubera** | Pitches itself as the "source of truth" for AI agents (Claude, ChatGPT, Grok). Essentials includes 5,000 AI operations/day | 2026 | $250/yr Essentials, $2,500/yr Black | [Kubera](https://kubera.com/) |

**Scale of these incumbents:**
- **Monarch.** $75M Series B on 23 May 2025, co-led by FPV and Forerunner ([Monarch](https://www.monarch.com/blog/series-b)). Valuation of $850M, ARR of about $60M at end-2025 and about $100M by Sep 2026, with growth "20x by the end of 2024" after Mint's shutdown. All of these are Sacra estimates. [Sacra](https://sacra.com/research/monarch-money-at-100m-arr/). iOS 4.9 from 122K ratings. [App Store](https://apps.apple.com/us/app/id1459319842)
- **Copilot.** $6M Series A led by Adjacent. 100,000+ subscribers. Profitable since 2023. Its ML categorisation "halved the number of manual re-categorizations". [Copilot](https://copilot.money/series-a). iOS 4.8 from 31K ratings. [App Store](https://apps.apple.com/us/app/id1447330651)
- **Rocket Money.** iOS 4.5 from 414K ratings. [App Store](https://apps.apple.com/us/app/id1130616675)

**User reception of the incumbents.** Praise centres on design and sync, and churn centres on data quality:
- Copilot: a reviewer cut their rating to one star because Amex transactions posted to the wrong date and support "attributed the problem to Plaid" (24 Nov 2025). [App Store](https://apps.apple.com/us/app/id1447330651)
- Monarch: "I love Monarch. I don't like subscriptions." (10 Mar 2024). [App Store](https://apps.apple.com/us/app/id1459319842)
- Rocket Money: a reviewer said the paid "lower my bills" feature cost more than it saved: "I wish I never got your app in the first place!" (17 Mar 2023). [App Store](https://apps.apple.com/us/app/id1130616675)

---

## 2. Indie, open-source and spreadsheet tools (the "control" segment)

| Tool | What's distinctive | Traction | Source |
|---|---|---|---|
| **Lunch Money** | Solo-founded (Jen Yip, Canada). Bootstrapped, "100% customer-funded", pay-what-you-want pricing, public API, multi-currency | 14k+ paying members in 30+ countries. 4 core staff. Founded 2019 | [Lunch Money about](https://lunchmoney.app/about/) |
| **Actual Budget** | Local-first, MIT-licensed envelope budgeting. Self-host or desktop | 30.7k GitHub stars, 3.5k forks, 5,927 commits (Dec 2026) | [GitHub](https://github.com/actualbudget/actual) |
| **Tiller** | Bank feeds into Google Sheets/Excel. "Your AI will change. Your spreadsheet doesn't." | $99/yr. About a decade operating. 4.8 stars (Sep 2024) | [Tiller](https://tiller.com/tiller-ai-data-layer/) |
| **Kubera** | Net worth across banks, crypto/DeFi, private equity, property, vehicles, trusts. "We don't sell data. We don't run ads." Dead-man's switch | No user count. "98% of users recommend". Bootstrapped 5-person team at 2020 launch | [Kubera](https://kubera.com/), (search snippet only: [TechCrunch 2020](https://techcrunch.com/2020/05/25/newton-mail-founder-returns-with-launch-of-personal-net-worth-tracker-kubera)) |

**Hacker News voice (why people choose these tools):**
- "I love Actual, one of the best local-first apps I've used." (slightknack) [HN 31206536](https://hn.algolia.com/api/v1/items/31206536)
- "the incumbents, like Mint, aren't really evolving or providing the privacy people want" (Ozzie_osman) [HN](https://hn.algolia.com/api/v1/items/31206536)
- "YNAB increased pricing recently and that didn't went well" (dwild) [HN](https://hn.algolia.com/api/v1/items/31206536)
- "has no recurring charge and is fully local" (poleguy, on YNAB4) [HN](https://hn.algolia.com/api/v1/items/31206536)
- Mar 2026 Ask HN post: bank-linked tools (Plaid, Tink) share sensitive data, spreadsheets are "too manual", and Firefly III and Actual are too complex to set up. [HN 47388256](https://hn.algolia.com/api/v1/items/47388256)

---

## 3. People using ChatGPT, Claude and Gemini directly

| Event | Date | Detail | Source |
|---|---|---|---|
| OpenAI acqui-hires **Roi** | 3 Oct 2025 | Roi was a 4-person AI portfolio app that had raised about $3.6M. Only the CEO joined OpenAI. App shut on 15 Oct 2025 | [TechCrunch](https://techcrunch.com/2025/10/03/with-its-latest-acqui-hire-openai-is-doubling-down-on-personalized-consumer-ai/) |
| OpenAI acqui-hires **Hiro** ("AI personal CFO") | 14 Apr 2026 | About 10 staff. Founder Ethan Bloch previously founded Digit. App shut 20 Apr, data deleted by 13 May | [The Next Web](https://thenextweb.com/news/openai-acquires-hiro-finance) |
| Era becomes the first PFM connector in the Claude directory | 6 May 2026 | Uses MCP and a regulated aggregator. Free tier reads balances and transactions. Live sync is paid | (search snippet only: [Business Wire](https://www.businesswire.com/news/home/20260506802708/en/)) |
| **ChatGPT Finances** | 15 May 2026 | US Pro preview. Plaid connects 12,000+ institutions. Dashboard of spending, subscriptions and portfolio. Data deleted within 30 days of disconnect. OpenAI says "more than 200 million users already ask ChatGPT financial questions every month" | [TechCrunch](https://techcrunch.com/2026/05/15/openai-launches-chatgpt-for-personal-finance-will-let-you-connect-bank-accounts/), [Plaid](https://plaid.com/blog/chatgpt-personal-finance-plaid/) |
| **Gemini + Google Wallet** | 13 Nov 2026 | US. Charts, subscription and price-rise detection, holiday budgets. Optional Plaid link for bank and card data. Read-only | [Google](https://blog.google/innovation-and-ai/products/gemini-app/google-wallet-gemini-app/) |

**The DIY CSV workflow and its problems.**
- Guides tell users to export a CSV, strip names and account numbers, and ask the LLM to categorise it. The method predates the official integrations. (search snippet only: [The Bricks](https://www.thebricks.com/resources/how-to-track-expenses-with-chatgpt))
- OpenAI's own help warns that breakdowns look wrong when transfers, credit card payments, reimbursements or pending duplicates are counted as spending. (search snippet only: [OpenAI help](https://help.openai.com/en/articles/20001222-finances-in-chatgpt))

**Reception is split between curiosity and distrust.**
- Tom's Guide headline: "What sane individual feels comfortable giving this level of access to OpenAI". [Tom's Guide](https://tomsguide.com/ai/chatgpt/what-sane-individual-feels-comfortable-giving-this-level-of-access-to-openai-chatgpt-can-now-be-your-financial-advisor-but-the-reactions-are-pretty-telling)
- On HN: "Connecting a llm to your bank account, hmm?" (trick-or-treat), against "It's just the same data that open banking APIs would give you" (dbbk). [HN 48271942](https://hn.algolia.com/api/v1/items/48271942)
- On chat-based logging: "Nobody's gonna dictate all their financial transactions into an app." (JojoFatsani). Another commenter said touch-screen typing is "error-prone and slow". [HN 44885878](https://hn.algolia.com/api/v1/items/44885878)

**Why it matters.** The question-answering layer ("where did my money go?") is now free inside an assistant people already pay for. Standalone apps are responding by becoming data layers behind MCP (Tiller argues exactly this). [Tiller](https://tiller.com/tiller-ai-data-layer/)

---

## 4. Capture channels: receipts, SMS/email, wallets

### Receipt scanning and OCR
- The App Store is crowded with "GPT Vision + OCR" receipt apps. Many market on-device OCR as a privacy feature. None publishes install or revenue numbers. (search snippet only: [App Store search results](https://apps.apple.com/us/app/receiptbrain/id6761580125))
- Monarch lists receipt scanning among its AI features (search snippet only: [Sacra](https://sacra.com/c/monarch-money/)). Receipts are becoming a feature inside larger apps, not a business on their own (inferred).
- One indie founder reported that LLM inference cost $0.0026 per receipt and that Tesseract OCR "dropped 13 of 33 items" on one receipt before they moved to an LLM. Self-reported. (search snippet only: [Indie Hackers](https://www.indiehackers.com/product/bitespend-2))

### SMS and email parsing (India-led, Android-only)
- **Axio (formerly Walnut).** Reads only transactional SMS. It "does not read your personal SMSs or upload any sensitive data". It has since pivoted into BNPL and personal loans at 14-35% p.a. through NBFC CapFloat. [APKMirror listing](https://www.apkmirror.com/apk/axio-digital-pvt-ltd/axio-expense-tracker-bnpl/axio-expense-tracker-bnpl-8-6-0-release/). This is the same pattern as Cleo: tracking is the hook and credit is the business.
- **Cashiro.** Open source (GPLv3), parses SMS with regex across 80+ banks in 14 countries, works "100% offline", and offers optional on-device Qwen 2.5 chat. [F-Droid](https://f-droid.org/en/packages/com.ritesh.cashiro/)
- **Rocket Money Rowan.** Can manage "connected Gmail access", so email is now an agent data source too. [Rocket Money help](https://help.rocketmoney.com/en/articles/16760933-what-is-rowan)
- **Platform limit.** iOS does not let third-party apps read SMS. This channel is Android-only, and iPhone apps have to use other workarounds (search snippet only: [getfinny blog](https://getfinny.app/blog/sms-expense-tracking-app)).

### Apple Wallet / FinanceKit
| Item | Detail | Source |
|---|---|---|
| Launch | 6 Mar 2024, iOS 17.4. Apple Card, Apple Cash, Savings. Launch partners YNAB, Monarch, Copilot | [TechCrunch](https://techcrunch.com/2024/03/06/apple-releases-a-new-api-to-fetch-transactions-from-apple-card-and-apple-cash/amp) |
| Countries | **US and UK only.** UK requires iOS 18.4+ and uses open banking (Barclays, HSBC, Lloyds, Monzo, NatWest, Santander and others) | [Apple Developer](https://developer.apple.com/financekit) |
| Gate | Apple grants an entitlement per bundle ID. The app must be in the Finance category on the US/UK App Store and offer PFM tools | [Apple Developer](https://developer.apple.com/financekit) |
| Adopters | YNAB added UK Apple Wallet linking on 29 Jul 2025 | [YNAB](https://www.ynab.com/whats-new/connect-to-your-accounts-through-apple-wallet-in-the-uk) |
| Australia | Not supported. Apple's page lists only the US and UK (inferred from the list) | [Apple Developer](https://developer.apple.com/financekit) |

### Google Wallet
- No public third-party API for reading transactions was found. Google's own Gemini reads Wallet data (Nov 2026, US only) through optional Plaid links. [Google](https://blog.google/innovation-and-ai/products/gemini-app/google-wallet-gemini-app/)
- The platform owners are keeping wallet transaction data for their own assistants (inferred).

---

## 5. Funding, exits and shutdowns: where money and momentum are (2021-2026)

| Date | Event | Signal | Source |
|---|---|---|---|
| Dec 2021 | Rocket Companies buys **Truebill** for $1.275B cash (about $100M ARR, under 13x). Rebranded Rocket Money | A bill-cancellation and negotiation product sold at a large price | [TechCrunch](https://techcrunch.com/2021/12/20/rocket-companies-buys-truebill-for-1-275b/) |
| Dec 2021 | Oportun buys **Digit** (automated saving) for about $211M | Savings app absorbed by a lender | (search snippet only: [SEC 10-K](https://www.sec.gov/Archives/edgar/data/1538716/000153871622000019/oprt-20211231.htm)) |
| Aug 2022 | Zip shuts **Pocketbook** (AU). 800,000 users' data deleted | AU PFM is hard to monetise | (search snippet only: [Startup Daily](https://www.startupdaily.net/topic/fintech/zip-owned-money-management-app-pocketbook-is-shutting-down/)) |
| Dec 2022 | Westpac shuts **MoneyBrilliant** (AU) | Same | (search snippet only: [Savings.com.au](https://www.savings.com.au/news/westpac-axes-budgeting-app-moneybrilliant)) |
| Nov 2023 to Mar 2024 | Intuit closes **Mint** (3.6M MAU in 2021). Users pushed to Credit Karma, which "does not offer the ability to set monthly and category budgets" | Free, ad-supported PFM failed. Millions of users moved | [Engadget](https://www.engadget.com/intuit-is-closing-down-mint-its-popular-free-budget-tracking-app-054145229.html) |
| Mar 2024 | **Copilot** $6M Series A. Profitable, 100k+ subs | Capital-efficient premium iOS app | [Copilot](https://copilot.money/series-a) |
| Year unverified (closed 10 Nov) | **Status Money** closes, users moved to Simplifi | Consolidation | (search snippet only: [FinTech Futures](https://www.fintechfutures.com/paytech/pfm-downturn-continues-as-status-money-closes-down)) |
| Mar 2025 | **Cleo** $38.8M convertible. $17M FTC settlement | Credit-led AI coach scales and draws regulators | [Sacra](https://sacra.com/c/cleo) |
| May 2025 | **Monarch** $75M Series B ($850M reported) | Main winner of the Mint shutdown | [Monarch](https://www.monarch.com/blog/series-b), [Sacra](https://sacra.com/research/monarch-money-at-100m-arr/) |
| Oct 2025 | OpenAI acqui-hires **Roi**, app shut | Foundation-model labs pull PFM talent | [TechCrunch](https://techcrunch.com/2025/10/03/with-its-latest-acqui-hire-openai-is-doubling-down-on-personalized-consumer-ai/) |
| Nov 2025 | **Range** $60M Series C | AI is cutting the cost of human advice | [Range](https://www.range.com/blog/range-raises-60m) |
| Apr 2026 | OpenAI acqui-hires **Hiro**, app shut | Same | [The Next Web](https://thenextweb.com/news/openai-acquires-hiro-finance) |
| May 2026 | ChatGPT Finances (Plaid). Era on Claude | The assistant becomes the PFM front end | [TechCrunch](https://techcrunch.com/2026/05/15/openai-launches-chatgpt-for-personal-finance-will-let-you-connect-bank-accounts/) |
| Aug 2026 | Rocket Money **Rowan** agent | Assistants move from chat to taking actions | [Rocket Money help](https://help.rocketmoney.com/en/articles/16760933-what-is-rowan) |
| Nov 2026 | Gemini reads Google Wallet | Platform owners use their own data | [Google](https://blog.google/innovation-and-ai/products/gemini-app/google-wallet-gemini-app/) |

**Patterns:**
1. **Free and ad-supported dies (Mint, Pocketbook). Paid subscription survives** (Monarch, Copilot, Lunch Money, Tiller).
2. **The biggest revenue comes from credit or actions, not insight.** Cleo makes 62% from cash advances, Axio has moved into loans, and Rocket Money/Truebill charges for negotiation.
3. **AI labs buy teams, not users.** Roi and Hiro were both shut within a week of acquisition.
4. **"AI" funding goes to advice (Range, Origin) and to incumbents with distribution (Monarch).** No pure "AI expense tracker" raised a notable round in the period found (inferred from search coverage).

---

## 6. Where the market is going

1. **Chat is becoming a commodity.** ChatGPT, Gemini and Claude now answer "where did my money go?" for US users at no extra cost. Every incumbent has shipped an assistant. An AI chat feature no longer differentiates a product (inferred from section 1 and 3 evidence).
2. **From answers to agents.** Rowan cancels subscriptions and negotiates bills. Copilot's Money Assistant proposes edits for approval. The value is moving to actions that save money, which can be measured as dollars saved.
3. **PFM apps become data layers behind MCP.** Tiller, Copilot, Monarch and Kubera all expose MCP. The durable asset is clean, categorised, user-owned data. [Tiller](https://tiller.com/tiller-ai-data-layer/)
4. **Data access is the moat.** It is controlled by Plaid in the US, Apple in the US/UK and Google in the US. Australia relies on the Consumer Data Right (CDR) and has no FinanceKit.
5. **Trust and privacy are rising objections.** There is pushback against connecting LLMs to bank accounts. Local-first tools have devoted users (Actual 30.7k stars, Cashiro offline). Tiller and Monarch both stress that their AI is opt-in and that user data is not used for training.

## 7. Gaps and opportunities (white space for a student team)

| Gap | Evidence | Why a student team could own it |
|---|---|---|
| **AU-first AI assistant over CDR / CSV data** | ChatGPT Finances, Gemini Wallet and Rowan are US-only. FinanceKit is US/UK only. AU dedicated PFM apps have a history of closure (Pocketbook, MoneyBrilliant) | Global players are not prioritising AU. Bank CSV export plus an LLM works today without CDR accreditation |
| **Clean categorisation that handles transfers, refunds and splits** | OpenAI's own help warns about transfers and duplicates inflating spending. Copilot users churn over wrong dates. Copilot's ML only "halved" manual recategorisation | Narrow, measurable target ("% of transactions needing manual fix"). Data accuracy, not the chat UI, is the product |
| **Fast manual and semi-automatic capture for people without clean bank feeds (students, casual and cash workers, share-houses)** | "Touch screen typing is error-prone and slow". "Nobody's gonna dictate all their transactions". SMS parsing is Android-only | Combine receipt photo, a share-sheet from bank apps and notification parsing. Students are the target users, so they can test with peers |
| **Privacy-first and local-first with optional AI** | Ask HN: Plaid/Tink feel invasive, Actual is too complex to set up. Cashiro shows on-device LLMs are feasible | "Local-first and simple to set up" is unclaimed in AU (inferred) |
| **Action-based value for low-income users without predatory credit** | Cleo's money comes from cash advances and drew an FTC settlement. Axio moved into 14-35% loans | Measurable value such as subscriptions cancelled, bill-shock alerts and Centrelink/HECS-aware forecasting, with no lending |
| **Shared and group expenses (share-houses, couples)** | Quicken AI Chat is "not available in shared spaces". Monarch reviewers praise couples features | A student share-house is a natural first segment (inferred) |

**Advice for the A3 slide.** Do not pitch "AI chat for your money". ChatGPT has that market at a scale of 200M+ monthly users. Pitch a measurable outcome in an underserved market, such as "minutes to log a week" or "dollars of forgotten subscriptions found" for Australian students and young renters.
