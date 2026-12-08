# 11. Local slot (Malaysia): payment fragmentation, bank-bundled trackers, open finance, youth money

Researched 7 Dec 2026. Scope is the Malaysian landscape for the "local" competitor on the slide. Money Lover, Spendee and the basic MAE / TNG GOfinance profiles are in `06-regional-apac.md` and are not repeated here. Play Store figures were pulled on 7 Dec 2026 with `google-play-scraper` (country=MY); review text is quoted verbatim with its review link. Reddit (`reddit.com` and the Pullpush API) refused automated access this session ("Blocked" and "Rate limit exceeded"), so the user voice here comes from Play Store reviews, App Store listings and press.

---

## 0. Recommendation for the slide (local competitor)

**Pick: MAE by Maybank2u, "Expenses" feature.** One line: Maybank's banking and e-wallet app that auto-logs and categorises your Maybank card, account and QR spending, with manual cash entries.

Why this one:
1. **The interviewees named it.** Their complaint that Maybank's AI categorisation "wasn't very accurate" also appears in Play reviews (section 6). A competitor the user already uses gives a stronger slide than one they have never heard of.
2. **Closest functional overlap.** It already does what the interviewees asked for (automatic, categorised tracking), but only for Maybank. "Spending from other banks and e-wallets has to be added manually" ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)). That single-bank limit is the team's opening.
3. **Measurable reach.** 14.0M Play installs, rated 4.27 from 126K ratings (Play, scraped 7 Dec 2026). MAE is the #2 e-wallet: 44% of e-wallet users used it in the past three months, behind TNG at 78% ([Ipsos via Malay Mail, Dec 2025](https://www.malaymail.com/news/malaysia/2025/12/02/three-in-five-malaysians-now-use-digital-payments-ipsos-study-finds/200476)). Ipsos's April 2026 survey puts MAE at 53% (+9 points), behind TNG at 81% ([Ipsos E-wallet Landscape 2026](https://www.ipsos.com/sites/default/files/ct/news/documents/2026-08/Aug%20-%20E-wallet%20Landscape%202026%20%28EN%29_0.pdf)).
4. **Weak spot for 2c.** Maybank publishes no engagement number for the Expenses feature. Show its reach (installs, Ipsos share) and quote the category-error reviews. Do not invent a usage figure. For the Tabung figures (feature use and impact) and our coding of 20,000 MAE Play reviews, see [12-local-player-mae-vs-ryt.md](12-local-player-mae-vs-ryt.md).

**Alternate, if the slide needs a startup with a measured key feature: Ryt Bank (Ryt AI).** It launched Aug 2025 and had 1.2M customers about seven months later. "Close to half" of users have tried Ryt AI, and "Customers who engage with Ryt AI return to the app at nearly twice the rate of those who don't" ([RinggitPlus, 2026](https://ringgitplus.com/en/blog/bank-news/ryt-bank-hits-1-2-million-customers-as-malaysians-turn-to-ai-led-banking.html)). The drawback is that Ryt AI mainly does transfers and bill payments. Spending insight is a side feature, and it only covers Ryt's own account.

**Not recommended: TNG eWallet GOfinance.** It has the largest reach ("Trusted by over 28 million Malaysians", [Play listing](https://play.google.com/store/apps/details?id=my.com.tngdigital.ewallet&hl=en&gl=MY)). But the press has given its tracker one sentence ([Lowyat, Jul 2024](https://www.lowyat.net/2024/326118/tng-ewallet-gains-new-gofinance-feature/)), and only 1 of the 1,500 recent TNG reviews scraped mentions managing expenses. There is not enough evidence about the feature to fill 2a to 2c.

---

## 1. Payment fragmentation: the numbers

| Metric | Value | Date | Source |
|---|---|---|---|
| E-payment transactions | 18.4B (2024: 14.7B), +25% | 2025 | [BNM Annual Report via Malay Mail, Mar 2026](https://www.malaymail.com/news/money/2026/03/31/contactless-and-duitnow-qr-transactions-rise-25pc-in-2025-malaysians-make-538-payments-each-on-average/214496) |
| E-payments per capita | 538 (2024: 432) | 2025 | same |
| DuitNow QR volume | 3.0B, doubled from 1.5B; ~3M QR touchpoints | 2025 | same; [TNGlobal, May 2026](https://technode.global/2026/05/05/malaysias-duitnow-qr-more-than-doubled-in-2025-to-three-billion-transactions/) |
| Average e-money transaction size | RM43 (2024: RM33) | 2025 | Malay Mail / BNM AR |
| Debit vs credit card growth | Debit +20.5% vs credit +10.9%; avg debit ticket RM69 | 2025 | same |
| Contactless card payments | 2.0B transactions, +20.3% | 2025 | same |
| Mobile banking share of online banking | 64% | 2025 | same |
| PayNet-processed transactions | 8.44B; ~260 per second; non-bank volume +71.7% | 2025 | [PayNet, Apr 2026](https://paynet.my/about-us/media-centre/press-release/8-44-billion-transactions-processed-in-2025-as-digital-payments-become-malaysians-preferred-way-to-pay.html) |
| Non-cash payment use (past 3 months) | 72% of Malaysians; e-wallet usage "reaching 81%" | Apr 2026 survey | [Ipsos E-wallet Landscape 2026](https://www.ipsos.com/en-my/ipsos-press-release-e-wallet-landscape-2026) |
| E-wallet incidence among e-wallet users | TNG 78%, MAE 44%, ShopeePay 10%, Setel 6%, GrabPay 4% | 2025 | [Ipsos via Malay Mail, Dec 2025](https://www.malaymail.com/news/malaysia/2025/12/02/three-in-five-malaysians-now-use-digital-payments-ipsos-study-finds/200476) |
| Heaviest e-wallet age band | 25 to 34 ("nearly two in three used them") | 2025 | same |
| E-wallet use for F&B | 75%, +15 pts year on year | 2025 | same |
| BNPL active accounts | 9.2M (+22.7%); 173.9M transactions in H1 2026 | Jun 2026 | [The Star, Oct 2026](https://www.thestar.com.my/news/nation/2026/10/20/buy-now-pay-later-transactions-surge-over-20-in-first-half-of-2026-parliament-heard) |

**How many wallets does a young Malaysian juggle?** Ipsos found that "most people rely on just one or two e-wallets" ([Malay Mail, Dec 2025](https://www.malaymail.com/news/malaysia/2025/12/02/three-in-five-malaysians-now-use-digital-payments-ipsos-study-finds/200476)). Add at least one bank account and card, plus BNPL (SPayLater etc.) and cash. A typical student therefore has roughly 3 to 5 places money moves through (inferred from the Ipsos wallet count, plus the BNPL and debit-card data above, plus the interviewees' "banks + e-wallets + ShopeePay"). No published survey counts accounts per person in Malaysia. If the slide needs that number, add the question to the team's own interviews.

**Play Store footprint (scraped 7 Dec 2026, gl=MY):**

| App | Installs (exact) | Rating (count) |
|---|---|---|
| TNG eWallet | 39.3M | 4.75 (1.03M) |
| MAE by Maybank2u | 14.0M | 4.27 (126K) |
| Boost (e-wallet) | 10.3M | 3.93 (174K) |
| Money Lover (global) | 8.9M | 4.49 (208K) |
| CIMB OCTO MY | 5.6M | 4.90 (78K) |
| BigPay | 3.7M | 3.11 (32K) |
| GXBank | 2.4M | 4.08 (13.6K) |
| Ryt Bank | 1.5M | 4.68 (9.5K) |
| AEON Bank | 0.98M | 3.72 (2.2K) |
| Boost Bank | 0.57M | 4.04 (4.4K) |

---

## 2. Bank and e-wallet built-in money tools

| Player | Users | Spending-insight feature | Reception (evidence) | Limitation |
|---|---|---|---|---|
| **MAE (Maybank)** | 14.0M installs | "Expenses" auto-categorises Maybank accounts, cards and QR; manual cash entries; Tabung goals ([06 file](06-regional-apac.md); [Play](https://play.google.com/store/apps/details?id=com.maybank2u.life&hl=en&gl=MY)) | Mixed. Praise: "The latest expense tracker update is highly functional and helps me budget easily" ([Ashiqin 710, 5 stars, Oct 2026](https://play.google.com/store/apps/details?id=com.maybank2u.life&reviewId=69c0fea6-d730-47bb-a040-2c45047fa9a7)). Complaints about categories (section 6) | Maybank only. Other banks and e-wallets are manual |
| **TNG eWallet (GOfinance)** | "over 28 million" ([Play](https://play.google.com/store/apps/details?id=my.com.tngdigital.ewallet&hl=en&gl=MY)) | "expense tracking tool helps users budget their spending" ([Lowyat, Jul 2024](https://www.lowyat.net/2024/326118/tng-ewallet-gains-new-gofinance-feature/)); listing: "track your spending" | Almost no feature-specific reviews (1 of the 1,500 scraped). Complaints are about QR speed | In-wallet spend only (inferred) |
| **GXBank** (Grab/Singtel) | 1.4M users, 450M transactions since launch ([RinggitPlus](https://ringgitplus.com/en/blog/bank-news/gxbank-crosses-1-4-million-users-after-two-years-of-operations.html)); "over 1.6 million" customers, FY2025 loss RM238.3M ([The Edge, Sep 2026](https://theedgemalaysia.com/node/818902)) | Saving Pockets; in-app financial tips: "74% of underserved customers found its in-app financial tips beneficial" (RinggitPlus) | One user left over statements: "I'll be switching back to TNG wallet atleast I can access my transaction as and when needed" ([kevin tan, 1 star, Dec 2024](https://play.google.com/store/apps/details?id=my.com.gxbank.app&reviewId=346fa1ee-2e86-4c7c-8743-463673bbca2e)) | Own account only. CEO says the focus is "plain vanilla term deposits" |
| **AEON Bank** (Islamic digital bank) | 0.98M installs | **Neko Sensei** AI coach (May 2026): "decipher a customer's transaction history to provide spending insights, budget summary and savings guidance"; weekly/monthly/annual reports ([Fintech News MY](https://fintechnews.my/58716/ai/aeon-bank-ai-neko-sensei/); [The Star, May 2026](https://www.thestar.com.my/business/business-news/2026/05/29/aeon-bank-introduces-ai-financial-coach-as-it-marks-second-anniversary)). **Financial Purr-Sona** (Oct 2026): four gamified personas such as "Boss Anti-Bazir" and "Hutang Slayer" ([Lowyat, Oct 2026](https://www.lowyat.net/2026/408361/aeon-bank-financial-purr-sona-feature/)) | "Monthly insight ... really helpful to monitor where your money is going, no need to write down manually" ([Luqman Hamdan, 4 stars, Jul 2025](https://play.google.com/store/apps/details?id=com.personal.adb&reviewId=adf3f357-c313-4743-adf2-2cc5c2caf86d)). "Neko Sensei & spending insights are very useful budget tools" ([YC Tan, 3 stars, Sep 2025](https://play.google.com/store/apps/details?id=com.personal.adb&reviewId=d7baa982-1649-4d76-8278-6a6fb8dd5e27)). The app is "laggy" (3.72 rating) | Own account only. Engagement is bought with vouchers (RM2, RM10) |
| **Ryt Bank** (YTL + Sea) | 1.2M customers in ~7 months; >25M transactions ([RinggitPlus](https://ringgitplus.com/en/blog/bank-news/ryt-bank-hits-1-2-million-customers-as-malaysians-turn-to-ai-led-banking.html)) | **Ryt AI** on the ILMU LLM (BM, English, Manglish): "track spending habits", reads receipts, bills and WhatsApp screenshots ([RinggitPlus, Aug 2025](https://ringgitplus.com/en/blog/bank-news/ryt-bank-launches-as-malaysias-first-ai-powered-bank.html)). It can act, not just answer: "the first time a regulator has approved conversational AI as the primary interface for core banking transactions" ([Computer Weekly](https://www.computerweekly.com/news/366634082/Ryt-Bank-taps-agentic-AI-for-conversational-banking)) | "Ryt AI is very useful (unexpectedly)" ([Young Shung, 5 stars, Jan 2026](https://play.google.com/store/apps/details?id=my.rytbank.app&reviewId=3916b13e-26e7-4741-b502-a1acee7c94fd)). "AI seem to be have hallucinations of ignore my transfer command" ([William Chee, 3 stars, Dec 2025](https://play.google.com/store/apps/details?id=my.rytbank.app&reviewId=814d9d44-3cb7-433b-af26-33a1566825a3)). "it takes 11 seconds to load cards/account/insights page" ([H K, 1 star, Apr 2026](https://play.google.com/store/apps/details?id=my.rytbank.app&reviewId=af68fc02-95bf-4d9a-88f1-9ddafa942501)) | Own account only |
| **CIMB OCTO** | 5.6M installs | Carbon tracker on card spend (Nov 2026), with monthly trends by spending category ([The Star](https://www.thestar.com.my/business/business-news/2026/11/23/cimb-introduces-carbon-footprint-tracker-on-octo-app)). No budgeting feature was found in this search | Highest rating (4.90). Tracking is rarely mentioned in reviews (8 keyword hits in 1,500) | CIMB only |
| **BigPay** (AirAsia) | 3.7M installs | Auto-categorised prepaid-card spend. "only tracks BigPay transactions, not a true expense tracker" ([Pocket Clear blog](https://pocketclear.app/blog/expense-tracker-malaysia.html), a competitor's blog) | "the app should be able to give a clear and easily accessible summary of monthly expenditure" ([Thomas Lau, 3 stars](https://play.google.com/store/apps/details?id=com.tpaay.bigpay&reviewId=bf0298f8-e8c0-4c62-9f3a-7ef7d6ec1beb)) | BigPay card only. Rated 3.11 |
| **Boost / Boost Bank** | 10.3M / 0.57M installs | No insight feature found | "theres no monthly statement, its really hard to keep track my expenses" ([Nasz Hanafie, 1 star, Jan 2026](https://play.google.com/store/apps/details?id=my.com.myboost&reviewId=747b117c-639d-4155-816f-0e62ee1e00ba)) | Could not even export usable data |
| **KAF Digital Bank** | n/a | Nothing on spending insights was found this session | n/a | n/a |

**Pattern.** Every bank and wallet now ships some "where did my money go" view. The newest digital banks (AEON, Ryt) put an AI layer on top. Each one sees only its own ledger. No Malaysian bank or wallet shows spending across providers today (as of Dec 2026). Open finance obliges the large ones to start doing so from 2028 (section 3).

---

## 3. Open finance in Malaysia: status and what a third-party app can do

| Date | Event | Source |
|---|---|---|
| Aug 2025 | Governor: exposure draft "soon", policy finalised "by next year" | [The Star, Aug 2025](https://www.thestar.com.my/business/business-news/2025/08/15/bank-negara-to-issue-open-finance-exposure-draft-soon-finalise-policy-by-next-year---governor) |
| 18 Nov 2025 | Exposure draft. Mandated FSPs join as "data providers and data consumers, guided by reciprocity"; each must offer a consent dashboard | [Fintech News MY](https://fintechnews.my/55022/various/bnm-open-finance-exposure-draft/) |
| 17 Nov 2026 | **Final policy document issued.** Platform: Open Finance Malaysia (OFM), run by PayNet | [The Edge, Nov 2026](https://theedgemalaysia.com/node/826133) |
| **1 Jan 2028** | Banks with >1M active customers must share 12 months of transactions and balances (savings, current, FD, e-money, charge and credit cards) | The Edge; [RinggitPlus](https://ringgitplus.com/en/blog/featured/open-finance-rules-let-you-share-bank-data-with-other-firms-from-2028.html) |
| **1 Jan 2029** | Banks with >250K customers and **e-money issuers with >5M users** (inferred to cover TNG and Boost) | same |
| 1 Jan 2030 | DFIs; SME data | The Edge |

Key rules:
- Mandated institutions "must also offer a single account view in their app. This lets you see your balances and transactions from other banks and e-wallets inside one app after you agree" ([RinggitPlus](https://ringgitplus.com/en/blog/featured/open-finance-rules-let-you-share-bank-data-with-other-firms-from-2028.html)). **Implication:** from 2028 to 2029, MAE and probably TNG become cross-provider aggregators. The team's "money is scattered" wedge has a regulatory expiry date for users of large banks (inferred).
- "Apps that need regular access, such as to track your spending, can hold your consent for six months at most", with renewal prompts (RinggitPlus).
- **Can a third-party app read bank or e-wallet data legally?** Not through open finance before 2028. The policy's scope covers licensed banks, insurers and takaful operators, DFIs and eligible e-money issuers (BNM PD scope, as summarised in search results; the PDF URL returned 404 when opened). An unlicensed student app is not on that list and has no stated route to become a data consumer (inferred). Screen-scraping with bank credentials would conflict with BNM's one-secure-device rules (inferred from [RinggitPlus, 2022](https://ringgitplus.com/en/blog/personal-finance-news/bnm-announces-five-additional-safeguards-against-financial-scams-including-migrating-from-sms-otp.html)) and is not a viable approach.

**Practical workarounds (what local and regional apps actually do):**

| Route | Feasibility in Malaysia | Evidence |
|---|---|---|
| Android notification listener | Works technically. Apps such as Ping Budget read "the notifications your bank apps already send you" and store data on-device ([Play](https://play.google.com/store/apps/details?id=com.pingbudget&hl=en&gl=MY)), and Exp Tracker reads "bank and wallet notifications" ([Play](https://play.google.com/store/apps/details?id=com.ak.exptracker&hl=en&gl=MY)). It is fragile: "3rd party expense tracking app stopped seeing notifications from bigpay several months ago ... I have to manually enter all expenses" ([Andrey K, BigPay, 2 stars, Nov 2024](https://play.google.com/store/apps/details?id=com.tpaay.bigpay&reviewId=2b7aa223-fe9b-4b24-9fa3-ee30b22a376e)) | Best fit for "auto-track from e-wallet/bank notifications". **iOS does not let one app read another app's notifications** (inferred, not verified this session), which rules this out for iPhone users |
| SMS parsing | Weak. BNM has driven banks toward "a migration away from using SMS to notify customers of banking activities" since 2019 ([Yahoo/Bernama](https://malaysia.news.yahoo.com/bank-negara-wages-war-financial-045748730.html)). Google Play permits SMS permissions only for default SMS, Phone or Assistant handlers ([Play policy](https://support.google.com/googleplay/android-developer/answer/10208820?hl=en)) | India-style SMS trackers do not transfer to Malaysia |
| Email e-statement forwarding | Proven locally. **Finory** (Malaysian, Keennovation Sdn Bhd): "When you receive your card statement from banks, just forward it to a specific email address"; 4.7 from 150 ratings ([App Store MY](https://apps.apple.com/my/app/finory/id1512346194)) | Monthly batch, not daily. Card statements only |
| PDF/CSV statement import | Ping Budget imports "QFX/OFX, CSV, or PDF statements" | Good for catching up. Boost reportedly sends "unprocessed excel files" |
| Screenshot / receipt OCR + LLM | Ryt AI reads receipts and WhatsApp screenshots. RinggitWise does receipt scanning | Works on iOS too. Still one manual step per item |
| Manual with Malaysian categories | RinggitWise: "24 expense categories designed for Malaysian life — tol, petrol (RON95/97), TNG reload ... 250+ Malaysian merchant names recognised" ([App Store MY](https://apps.apple.com/my/app/ringgitwise/id6760920954)) | Indie, 3 ratings |

---

## 4. Malaysian startups and public tools in money management

| Name | What | Traction | Relevance |
|---|---|---|---|
| **Versa** (AHAM-backed) | Savings and investment app, RM10 minimum | >400K users; 30K use Auto Save; RM2.5B placed since 2021 ([Malay Mail, Jul 2026](https://www.malaymail.com/news/money/2026/07/17/versa-says-30000-malaysians-now-putting-savings-on-autopilot-through-its-app-rm25b-placed-in-funds-since-2021/228014)) | Shows Malaysian youth will automate saving. Not a tracker. Its CEO's line: "automating ... instead of relying on willpower alone" |
| **StashAway MY, KDI (Kenanga), Wahed, MYTHEO, BEST Invest** | SC-licensed robo-advisors | Fees 0.2 to 1.0% p.a. plus 8% SST ([Malaysia4u guide](https://malaysia4u.com/robo-advisor-guide)) | Adjacent (investing, not tracking) |
| **Raiz Malaysia** | Round-up micro-investing | "ceased operations in September 2024" (same source) | Round-up saving did not survive here |
| **Finory** | Credit-card PFM via forwarded e-statements | 4.7 (150 ratings), App Store MY | Closest local tracker startup. Small scale |
| **Leasy** | Bill splitter with OCR and DuitNow Request; planned budgeting | PayNet/Finexus tie-up, Dec 2022 ([Malaysiakini](https://www.malaysiakini.com/announcement/646553)) | Shows the PayNet sandbox route for startups |
| **RinggitWise** | Malaysia-specific manual tracker with an AI coach | 3 ratings, indie developer | Localisation done well, no reach |
| **Pocket Clear** | Offline manual tracker, RM4.90/month Pro | Its own blog says "no app can auto-import TNG eWallet transactions" | Confirms the price point the interviewees named (RM5 to 10) |
| **Belanjawanku (EPF)** | Budget plus tracker built on SWRC minimum-expenditure research | 48 ratings ([App Store MY](https://apps.apple.com/my/app/belanjawanku/id1632408106)). Reviewer: "i can only see my latest 11 transactions of each month" | Public-sector tool, low engagement. Its budget benchmarks could be reused |
| **CTOS, AKPK** | Credit score; AKPK budgeting and debt counselling | AKPK co-ran the SPayLater survey (section 5) | Possible distribution partners rather than competitors |

No Malaysian-founded expense tracker with meaningful scale was found. The local market is split between bank- and wallet-bundled tools and global apps (Money Manager, Money Lover, Spendee). StashAway's Oct 2026 guide recommends only global apps plus MAE ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).

---

## 5. Youth money behaviour

| Finding | Number | Source |
|---|---|---|
| Financial knowledge rose but behaviour did not | Knowledge 60.2% (2021) to 62.9% (2024); "Only 58% of Malaysians actively save ... many cannot withstand a RM1,000 emergency" | [BNM Deputy Governor speech, Oct 2025](https://www.bis.org/review/r251002n.htm) (FCI Survey 2024) |
| Impulsive online spending | 31% "spend more impulsively online" | same |
| MYFLIC index | 59.1 (2021: 59.0) | [The Star, Mar 2025](https://www.thestar.com.my/business/business-news/2025/03/25/saving-remains-a-struggle-despite-financial-awareness) |
| Under-30 debt (AKPK) | 53,000 under-30s owe ~RM1.9B; 28% of working adults borrowed to buy essentials | [MOF/Bernama, Oct 2024](https://mof.gov.my/portal/en/news/press-citations/akpk-reports-53-000-under-30s-owe-rm1-9-bln-amir-hamzah) |
| Youth bankruptcies | Aged 30 and under: 332 (Jan to Sep 2025) vs 208, nearly +60% | [RinggitPlus](https://ringgitplus.com/en/blog/personal-finance-news/rising-personal-bankruptcies-highlight-growing-financial-strain-in-malaysia.html) |
| BNPL youth share | "young people accounted for almost 40% of all BNPL transactions"; low-income groups ~70% of active users | [The Star, Oct 2026](https://www.thestar.com.my/news/nation/2026/10/20/buy-now-pay-later-transactions-surge-over-20-in-first-half-of-2026-parliament-heard) |
| BNPL as budgeting | SPayLater/AKPK survey (n=18,100): >70% say BNPL is their only credit option; ">40% ... use SPayLater instalments for budgeting purposes"; 74% see credit as a day-to-day necessity. Provider-run survey | [The Star, Dec 2026](https://www.thestar.com.my/starpicks/2026/12/02/bnpl-bridges-credit-access-gap-for-over-70-of-users-spaylater-akpk-survey-finds) |
| BNPL regulation | Consumer Credit Act 2025 (Act 873); affordability checks; stricter checks above RM1,500 from 2027 | The Star Oct 2026; RinggitPlus bankruptcy article |
| Gen Z saving | 4 in 10 save >RM500/month (2024: 36%); only 11% save nothing; 47% could cover 1 to 3 months of expenses | [RMFLS 2025](https://ringgitplus.com/en/blog/personal-finance-news/rmfls-2025-how-gen-z-and-lower-income-malaysians-are-quietly-building-better-money-habits.html) |
| Scams | 25.3% lost money to a scam in the past 12 months; 21% met an AI or deepfake scam | [RMFLS 2026](https://ringgitplus.com/en/ringgitplus-malaysian-financial-literacy-survey-2026/) (n=3,005) |
| Students | "PTPTN loans are very helpful, but for some students they are no longer enough to cover education and living expenses" | [Malay Mail, Aug 2026](https://www.malaymail.com/news/malaysia/2026/08/19/ahead-of-budget-2027-higher-education-students-call-for-expanded-assistance-to-manage-rising-living-expenses/231918) |
| Young earners' debt load | A 29-year-old pays "about RM3,000 monthly just to pay his debts ... over 60% of his salary" | [The Star, Mar 2026](https://www.thestar.com.my/news/nation/2026/03/17/young-msians-find-themselves-in-growing-debt-trap) |

Read for the slide: young Malaysians know more than they act on. BNM's own framing is that "knowledge alone is not enough". This supports a product that automates capture and nudges behaviour rather than one that teaches.

---

## 6. User voice (Play Store, MY)

**MAE Expenses: categorisation is the complaint, which matches the interviews**
- "Always encounter error can not update categories for expenses. Not sure why still having this function since it is not functioning" ([Pei Ting, 1 star, Jul 2026](https://play.google.com/store/apps/details?id=com.maybank2u.life&reviewId=c9ab670a-5958-47a4-985c-525c7bda1db6))
- "the expense tracker is not responsive enough ... There's no 'exclude' function in expense tracker for a transaction that I do not want to include in my monthly expenses" ([Jia Huan Chow, 3 stars, Jul 2026](https://play.google.com/store/apps/details?id=com.maybank2u.life&reviewId=dc47828e-4b20-4922-a8e3-65dccff37065))
- "Expenses update categories getting less error ✌🏻 still few can't save selection thou" ([Wan Othman Jaffar, 3 stars, Oct 2026](https://play.google.com/store/apps/details?id=com.maybank2u.life&reviewId=9a52099c-0ce1-4ea4-85c4-e66a43547e3c))
- Most MAE reviews are about crashes on Android 17 and Secure2u, not the tracker. Tracking is a secondary feature inside a banking app.

**Bank AI insights: liked when they replace manual logging, disliked when slow**
- AEON: "no need to write down manually what you spend" (Luqman Hamdan, above). "Sangat2 user friendly dan ada monthly expenses secara automatic" ([Ahmad Aizudin, 5 stars, Apr 2026](https://play.google.com/store/apps/details?id=com.personal.adb&reviewId=87a79ea7-7e69-44be-9450-296a7c87376a))
- Ryt: "loads so slowly including the insight menu" ([Rhino, 4 stars, Sep 2026](https://play.google.com/store/apps/details?id=my.rytbank.app&reviewId=4fdb9e07-2125-49cc-bd34-80831be90763))

**Global trackers used by Malaysians: paywall betrayal and multi-wallet friction**
- Money Lover: "I paid for lifetime premium RM100+ on 18 Aug 2018 ... my account now became free account" ([K N, 1 star, Oct 2025](https://play.google.com/store/apps/details?id=com.bookmark.money&reviewId=ca9a06a4-353b-41a1-9ccb-29159dadd544)). This is relevant to the interviewee who prefers a one-time payment: lifetime deals that get revoked destroy trust.
- Money Lover: "All my data saved from months ago can't be accessed unless I get the paid version. Now, my budget amounting to RM 10100.00 is in a mess" ([Stibon Raj Sundang, 1 star, Dec 2023](https://play.google.com/store/apps/details?id=com.bookmark.money&reviewId=724a262b-9c88-40f1-b4cb-fc08272081d0))
- Money Lover: "Transfer between ewallet very hard to search ewallet if many wallet" ([zulfiqar zaki, 1 star, Jun 2026](https://play.google.com/store/apps/details?id=com.bookmark.money&reviewId=d290d905-62b4-489d-96a3-1dbecf9e689c)). Malaysians do model each e-wallet as a separate account, and the UI does not scale to that.

**Data access frustration**
- Boost: no monthly statement; support sends "unprocessed excel files". GXBank: couldn't get a mid-month statement. BigPay: notification capture broke. Each one makes cross-provider tracking harder.

Not found this session: subscription-cancellation complaints specific to Malaysia (AEON's recurring-spend flag is the only local feature aimed at subscriptions, per search results; not opened), and Lowyat forum or Reddit threads (both blocked or not indexed).

---

## 7. Gaps and opportunities

1. **Cross-provider view before 2028.** No Malaysian app today shows Maybank + TNG + ShopeePay + GrabPay + cash in one place automatically. Open finance only obliges banks with >1M customers to do so from 1 Jan 2028, and large e-wallets from 2029. A student product has a window of about 1 to 2 years, after which the wedge shrinks for users of big banks (inferred). Plan the pitch around that window, and around coverage the banks will not have: cash, small wallets, BNPL.
2. **Android notification capture tuned for Malaysian alert formats.** No Malaysian notification parser was found. Global ones (Ping Budget, Exp Tracker) exist and are fragile when a bank changes its alerts (BigPay review). Malaysian-specific parsers for TNG, MAE, ShopeePay and GrabPay alerts, with a fallback to screenshot OCR, are an unclaimed niche. iPhone users need the screenshot or statement route instead (inferred).
3. **Categorisation that learns, with an "exclude" button.** MAE users ask for this directly. RinggitWise's "correct it once and it remembers that shop" is the right pattern but has no users.
4. **BNPL and instalment visibility.** About 40% of BNPL transactions are by young people, and >40% of SPayLater users use instalments "for budgeting". No tracker reviewed treats SPayLater, Atome or Grab PayLater due dates as first-class items. This links to the interviewees' "forget to cancel subscriptions" (both are recurring obligations).
5. **Pricing trust.** RM4.90/month (Pocket Clear) matches the interviewees' RM5 to 10. A one-time option is credible only if it is never revoked (Money Lover backlash).
6. **Behaviour over literacy.** BNM itself says knowledge is up and behaviour is flat. Small automated nudges (streaks, auto-save à la Versa's 30K Auto Save users, AEON's personas) fit better than lessons.
