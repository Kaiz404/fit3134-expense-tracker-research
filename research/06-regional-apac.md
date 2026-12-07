# 06. Regional slot (Asia-Pacific / Southeast Asia): manual-entry and lightweight trackers

Research date: 7 Dec 2026. Store figures were read from the Google Play Malaysia storefront (`hl=en&gl=MY`) and Apple App Store pages on that date. Play "downloads" are the public install band (e.g. "10M+"). The exact install figure in brackets is the integer Google embeds in the same page's data, which is not shown in the UI (treat as approximate). Play in-app purchase (IAP) ranges are the first "per item" range on each page and are assumed to belong to that app (inferred).

Note on sources. Reddit blocks this research agent's crawler, so there are no Reddit quotes here. User voice comes from Google Play top reviews (on each Play page linked below), Apple App Store reviews and Product Hunt. Apple reviews were pulled from Apple's public review feed, `https://itunes.apple.com/{my|sg|au|us}/rss/customerreviews/page={1-3}/id={appId}/sortby=mostrecent/json` (app IDs: Money Lover 486312413, Money Manager 560481810, Spendee 635861140, Wallet 1032467659, Toshl 921590251, Splitwise 458023433, MAE 1481028763). Each Apple quote is tagged with reviewer handle, stars, storefront and date.

---

## 1. Snapshot table

| App (owner, HQ) | Play downloads (exact, Dec 2026) | Play rating (reviews) | App Store rating | Pricing (MY) | Bank sync? |
|---|---|---|---|---|---|
| Money Lover (Finsify, Hanoi VN) | 5M+ (8.86M) | 4.5 (208K) | 4.5 (1.3K, MY) | Freemium. Premium lifetime RM99.90. "Linked Wallet" bank sync RM8.90-12.90/mo or RM104.90-109.90/yr. "Banks in Malaysia" add-on RM9.90 | Paid add-on, patchy |
| Spendee (SPENDEE a.s., Prague CZ) | 1M+ (2.95M) | 4.4 (64.8K) | n/a | IAP RM3.90-499.99 | Premium only |
| Wallet (BudgetBakers s.r.o., Prague CZ) | 10M+ (13.57M) | 4.8 (390K) | n/a | IAP RM2.49-599.99 (incl. lifetime) | Premium only, 15K+ banks claimed |
| Money Manager (Realbyte Inc., Seoul KR) | 10M+ (23.38M) | 4.8 (471K) | 4.8 (8.3K, MY) | Free with ads. RM10.90/mo or RM89.90/yr | None (manual only) |
| Toshl Finance (Toshl Inc., Slovenia) | 1M+ (1.92M) | 4.6 (31.7K) | n/a | Free (2 accounts, 2 budgets). Pro / Medici paid, IAP RM3.50-174.99 | Medici tier only |
| Monee (Stephan Lerner, Germany) | 50K+ (72.7K) | 5.0 (2.81K) | n/a | Free, donation IAP RM3.29-39.29 | None |
| Splitwise (Splitwise Inc., Providence US) | 10M+ (36.13M) | 4.6 (195K) | 4.0 (30K, US) | Free with daily entry cap. Pro US$4.99/mo or US$39.99/yr | n/a (shared ledger) |
| Tricount (bunq, NL) | 10M+ (18.62M) | 4.8 (197K) | n/a | "100% free with no ads or limits" (listing). IAP RM14.99 | n/a |
| MAE by Maybank2u (Malayan Banking Berhad, MY) | 10M+ (14.01M) | 4.3 (126K) | n/a | Free (bank app) | Auto for Maybank only |
| Touch 'n Go eWallet (TNG Digital, MY) | 10M+ (39.29M) | 4.8 (1.03M) | n/a | Free (e-wallet) | Auto for in-wallet spend only |
| Seedly (MoneyHero Group, SG) | App discontinued 31 Dec 2025 | n/a | Removed | was free | was SG bank sync |

Play sources: [Money Lover](https://play.google.com/store/apps/details?id=com.bookmark.money&hl=en&gl=MY), [Spendee](https://play.google.com/store/apps/details?id=com.cleevio.spendee&hl=en&gl=MY), [Wallet](https://play.google.com/store/apps/details?id=com.droid4you.application.wallet&hl=en&gl=MY), [Money Manager](https://play.google.com/store/apps/details?id=com.realbyteapps.moneymanagerfree&hl=en&gl=MY), [Toshl](https://play.google.com/store/apps/details?id=com.thirdframestudios.android.expensoor&hl=en&gl=MY), [Monee](https://play.google.com/store/apps/details?id=app.monee&hl=en&gl=MY), [Splitwise](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=MY), [Tricount](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=MY), [MAE](https://play.google.com/store/apps/details?id=com.maybank2u.life&hl=en&gl=MY), [TnG eWallet](https://play.google.com/store/apps/details?id=my.com.tngdigital.ewallet&hl=en&gl=MY). App Store: [Money Lover MY](https://apps.apple.com/my/app/money-lover-money-manager/id486312413), [Money Manager MY](https://apps.apple.com/my/app/money-manager-expense-budget/id560481810), [Splitwise US](https://apps.apple.com/us/app/splitwise/id458023433).

**Read of the table.** The top regional players by installs (Money Manager 23M, Wallet 13.6M, Money Lover 8.9M) are either fully manual or sell bank sync as a paid extra. Money Manager has no bank sync at all and still has the most installs and reviews of any pure tracker here (inferred from the table).

---

## 2. Per-app profiles

### Money Lover (Vietnam)
- **One-liner.** A phone ledger where you log income and spending into "wallets", with optional paid bank linking.
- **Problem.** Founder Huy Ngo "wanted to record his daily expenses on his smartphone but couldn't find a good mobile tool to do so" ([Vietcetera, Nov 2018](https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global)).
- **Segment.** Mass-market smartphone users across SEA. Users in 34 countries helped translate it ([Vietcetera](https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global)). Payers are users wanting multiple wallets, exports, no ads and bank linking.
- **Key feature and value.** Fast manual entry plus budgets that "predict future spending based on your history". The listing claims "Trusted by over 10 MILLION users", Google Top Developer and Editor's Choice since 2016 ([Play](https://play.google.com/store/apps/details?id=com.bookmark.money&hl=en&gl=MY)). It was the first mobile app in Asia to let users link ATM cards and auto-record card transactions, and was ranked number one in personal finance on Android and iOS in 2018 ([Vietcetera](https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global)).
- **Business model.** Vietnamese users paid a one-time fee, US users a small monthly charge (2018) ([Vietcetera](https://vietcetera.com/en/money-lover-a-vietnamese-built-fintech-mobile-app-going-global)). MY App Store now sells lifetime Premium (RM49.90-99.90) and a separate Linked Wallet subscription ([App Store MY](https://apps.apple.com/my/app/money-lover-money-manager/id486312413)).
- **Top complaints.**
  - Paywalling of old features: "I was not allowed to add pictures of bill/receipt to the transactions unless I buy the premium version... not allowed to view my previous month's transactions" (Ryan@X, 1 star, AU, Oct 2022, Apple RSS).
  - Bank sync does not deliver: "I've sign up for the auto connection with my bank account. But it does not record my spendings at all... Manually key in transections r fine" (mikk707, 1 star, MY, Apr 2021). "aside from not having enough bank options to link..." (GrumpyAussie, 1 star, AU, Jan 2023).
  - Manual credit-card logging is a chore: "Manual credit card expenses management is a bit waste of time. Some other apps already supported auto credit card sync" (EddyChongz, 4 stars, MY, Mar 2021).
  - Bugs in recurring transactions and exports (Play top reviews, Dec 2026).
- **What users love.** Longevity and speed: "I have used this app for 10 years. I love how easy it is to track my spending" (Play, Dec 2026). "you just hit the plus button, choose the date, category, amount, and you're set" (stoneydeth, 4 stars, MY, Mar 2021).

### Spendee (Czech Republic)
- **One-liner.** A visual budget app that combines manual logging, bank sync, an AI receipt scanner and shared wallets.
- **Owner.** Play developer is SPENDEE a.s. (Prague). The app's package name `com.cleevio.spendee` reflects its origin at Prague studio Cleevio (inferred from the package ID). No acquisition was found.
- **Segment.** Individuals and households. Listing claims "trusted by nearly 3,000,000 people" ([Play](https://play.google.com/store/apps/details?id=com.cleevio.spendee&hl=en&gl=MY)), consistent with the 2.95M embedded install figure.
- **No-bank-sync answers.** The listing is the most aggressive here on automating capture without bank feeds: "Google Wallet payments log themselves in the expense tracker, category included", "AI receipt scanner: Snap a photo and the receipt scanner creates the transaction for you... Your expense tracker stays complete without typing", and home-screen widgets to "log a new expense in one tap" ([Play](https://play.google.com/store/apps/details?id=com.cleevio.spendee&hl=en&gl=MY)).
- **Pricing.** Free "Basic plan includes one cash wallet and one budget", which StashAway calls restrictive. Bank sync and shared wallets need Premium ([StashAway MY, Nov 2026](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).
- **Top complaints.** The 2026 v6 redesign broke manual entry.
  - "unable to add transaction sometimes, only SCAN RECEIPT button shown, which asked you for subscription. Time to look for a new APP after 6 years" (StevieAngus, 1 star, SG, Sep 2026).
  - "the bank accounts sync has to be done manually everyday and frustratingly, sometime the app failed to sync" (Silojuku, 1 star, SG, Sep 2026).
  - "Bank sync has been broken for 6 months for me" (Neekchan, 1 star, SG, May 2026).
  - "when adding new transactions to previous dates it jumps again and again to today's transaction" (Play, Dec 2026).

### Wallet by BudgetBakers (Czech Republic)
- **One-liner.** A cross-platform money manager with dashboards, budgets and (paid) bank sync across 15K+ institutions.
- **Metrics.** Site claims 14M+ downloads, 4.7 rating, 50 languages, 15K+ bank connections ([budgetbakers.com, Dec 2026](https://budgetbakers.com/)). Play shows 10M+ (13.57M) installs and 4.8 from 390K reviews.
- **Segment.** Global individuals and families. Sister products Board (SME cash flow) and ShareCost (splitting) ([budgetbakers.com](https://budgetbakers.com/)).
- **Pricing.** Manual entry free, "Bank synchronisation is Premium," export also Premium ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).
- **Top complaints.** Bank sync reliability, especially outside the US.
  - "DONT YOU DARE PAY FOR THIS APP WAITING TO GET BANK SYNC OUTSIDE OF THE US" (eddrmj, 2 stars, US, Sep 2025).
  - "out of 30 days, expenses on 8 or 9 of the days are completely missing" (Lindseymathis, 3 stars, US, Oct 2025).
  - "no real-time bank sync. You have to wait 24hrs to see your expenses" (Play, Dec 2026).
- **Counter-signal.** A meaningful group chooses manual on purpose: "I've not synced my accounts because I closely monitor my spending and like to catch any ghost charges... I manually enter all my transactions" (FXRM16, 3 stars, US, Feb 2026). "I also prefer to input information manually" (Souvlaki666, 4 stars, US, Jan 2026).

### Money Manager by Realbyte (South Korea)
- **One-liner.** A no-frills double-entry "account book" for logging every expense by hand.
- **Metrics.** Biggest pure manual tracker here: 10M+ (23.38M) Play installs, 4.8 from 471K reviews ([Play](https://play.google.com/store/apps/details?id=com.realbyteapps.moneymanagerfree&hl=en&gl=MY)). 4.8 from 8.3K ratings on MY App Store ([App Store MY](https://apps.apple.com/my/app/money-manager-expense-budget/id560481810)).
- **Key feature.** Speed features for manual entry, not automation. "Bookmark function: You can easily input your frequent expenses all at once", built-in calculator, double-entry accounting so balances move with each entry ([Play](https://play.google.com/store/apps/details?id=com.realbyteapps.moneymanagerfree&hl=en&gl=MY)). StashAway's Malaysian guide ranks it first for "Manual daily logging" ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).
- **Pricing.** Free with ads. RM10.90/mo or RM89.90/yr ([App Store MY](https://apps.apple.com/my/app/money-manager-expense-budget/id560481810)).
- **What users love.** "I've tried most manual spending trackers on the Play Store and this one to me is the most complete" (Play, Dec 2026). "Love also the widget that allows me to go straight into keying new entry" (Dory Blue T, 5 stars, SG, Aug 2024).
- **Top complaints.** No sync, misleading card-link claims, plain design.
  - "Without connectivity to your card or syncing to your bank account this app is overly manual" (James.Yakull, 3 stars, AU, Nov 2024).
  - "I was wondering if you could look into integrating with mobile banking apps? For direct transaction recording" (Play, Dec 2026).
  - "It would be better if there is an option to add receipt image for user to make a tax relief claim" (NSyaAhmad, 3 stars, MY, May 2026). This is a Malaysia-specific job (LHDN tax relief) (inferred).

### Toshl Finance (Slovenia)
- **One-liner.** A playful multi-currency tracker with "4 taps" manual entry and paid bank connections.
- **Metrics.** Listing claims "more than 3 million people" and 14,000 bank connections ([Play](https://play.google.com/store/apps/details?id=com.thirdframestudios.android.expensoor&hl=en&gl=MY)). Play 1M+ (1.92M), 4.6 from 31.7K.
- **Key feature.** "quick & easy manual expense entry in only 4 taps", nearly 200 currencies including 30 crypto ([Play](https://play.google.com/store/apps/details?id=com.thirdframestudios.android.expensoor&hl=en&gl=MY)). Free tier limited to 2 accounts and 2 budgets ([toshl.com/pricing](https://toshl.com/pricing/)).
- **User voice.** "I'm sure it easily pays for itself and more by allowing me to control my expenses" (Play, Dec 2026). "Would rate 5 stars if I could link to my account and it track my expenses vs me having to remember to input manually everyday" (San Felipe 2, 4 stars, US, Jan 2019). "I LOVE using this app when it's NOT linked to my accounts! The manual entry helps me plan" (MBTina, 5 stars, US, Feb 2020).

### Monee (Germany, small indie)
- **One-liner.** A free, ad-free, no-signup tracker built around a three-field entry for individuals and shared households.
- **Key feature.** "Enter the amount, select a category, and optionally add a short note - that's it... No registration required - because it's annoying. No ads... No tracking... Free - because subscriptions are annoying." Shared accounts for "family, shared apartment, or other groups" ([Play](https://play.google.com/store/apps/details?id=app.monee&hl=en&gl=MY)).
- **Metrics.** 50K+ (72.7K) installs, 5.0 from 2.81K reviews. Donation IAP RM3.29-39.29.
- **Why it matters.** Small scale but the highest rating in the set, earned on anti-friction and anti-subscription positioning. "share accounts with other users like your family members and flat mates" (Play review, Dec 2026).

### Seedly (Singapore), now discontinued
- **One-liner.** Was a Singapore budgeting app with local bank sync, attached to a large personal-finance community.
- **History.** Founded about 2016, seed from East Ventures and NUS Enterprise, acquired by ShopBack in May 2018 to serve "millennials and young people across Southeast Asia", a region that "isn't blessed with many local consumer finance services" ([TechCrunch, May 2018](https://techcrunch.com/2018/05/07/shopback-seedly-acquisition/)). Later sold to CompareAsiaGroup (now MoneyHero Group) in Oct 2020.
- **Shutdown.** "discontinue the Seedly app (the app, not us!)" on 31 Dec 2025, with expense data "permanently and securely deleted" after 31 Mar 2026. The company keeps the community and content ([Seedly, Feb 2026](https://seedly.sg/posts/important-update-seedly-app-discontinuation/)). The app is gone from the App Store (Apple RSS returned no reviews, Dec 2026).
- **Lesson (inferred).** Even with bank sync and a strong community, a standalone SEA tracker did not survive as a product. The community and lead-gen (comparison) business did. A tracker in this region is hard to monetise directly.

### Splitwise (shared expenses, US-based, global)
- **One-liner.** A shared ledger that tracks "who owes who" for housemates, trips and couples.
- **Problem.** "reduce the stress and awkwardness that money places on our most important relationships". First use case listed: "Roommates splitting rent and apartment bills" ([Play](https://play.google.com/store/apps/details?id=com.Splitwise.SplitwiseMobile&hl=en&gl=MY)).
- **Metrics.** $20M Series A led by Insight Partners (Apr 2021), "tens of millions of registered users", about $90B in expenses tracked since 2011, growth "largely organic". Pro was $3/mo then. No revenue from transaction fees ([TechCrunch, Apr 2021](https://techcrunch.com/2021/04/28/splitwise-raises-20m-series-a-to-help-everyone-in-the-world-divvy-expenses)). Play 10M+ (36.13M), 4.6 from 195K.
- **Pricing now.** US App Store Pro at $4.99/mo and $39.99/yr ([App Store US](https://apps.apple.com/us/app/splitwise/id458023433)). The free tier caps new expenses per day. Users report 3 to 5 (reviews below).
- **Top complaints.** The daily cap is the churn trigger.
  - "Now you have to pay to input more than 5 expenses? Ridiculous. Not paying for an app to do math a spreadsheet can do for free" (US, 1 star, Oct 2026).
  - "the limit of three expenses a day (before the ads kick in) is a bit too tight" (Flammable Folkkung, 5 stars, US, Oct 2026).
  - "constant upselling and very limited daily expense activity. Going elsewhere" (frankandsnoop, 3 stars, AU, Sep 2025).
  - "annual subscription has made me stop using it" (Play, Dec 2026). "not worth €50 per year" (Play, Dec 2026).

### Tricount (Belgium, owned by bunq)
- **One-liner.** A free group-expense splitter for trips, rent and couples.
- **Metrics.** 5.4M users when bunq agreed to buy it (May 2022). Free and ad-supported with an optional Pro for CSV exports and stats. TechCrunch notes it "could act as the top of the funnel for Bunq products" ([TechCrunch, May 2022](https://techcrunch.com/2022/05/03/bunq-to-acquire-group-expenses-app-tricount)). Listing now claims "over 17 million users" and "100% free with no ads or limits" ([Play](https://play.google.com/store/apps/details?id=com.tribab.tricount.android&hl=en&gl=MY)). Play 10M+ (18.62M), 4.8 from 197K.
- **Takeaway (inferred).** Tricount wins Splitwise refugees by being free. Its owner monetises through banking, not the app.
- **Complaints.** Single payer per expense. Calculation bug and "no possible way to export our data (surely not for free)" (Play, Dec 2026).

### Malaysia: MAE by Maybank2u (bank tool)
- **One-liner.** Maybank's banking and e-wallet app with a built-in "Expenses" tracker and goal savings (Tabung).
- **Feature.** "It includes all your expenses from your Maybank accounts, cards, and QR transactions", sorted into categories such as Food, Utilities and Shopping. "You can even include your cash expenses manually with a few taps." Boosters: "Guilty Pleasure" moves money to savings when you overspend a category, and "Spare Change" rounds up to RM1/5/10 ([RinggitPlus, Oct 2020](https://ringgitplus.com/en/blog/e-wallet/maybank-launches-new-mae-by-maybank2u-app-offers-new-features-for-better-financial-management.html)).
- **Limit.** "Spending from other banks and e-wallets has to be added manually" ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).
- **Metrics.** 10M+ (14.01M) Play installs, 4.3 from 126K ([Play](https://play.google.com/store/apps/details?id=com.maybank2u.life&hl=en&gl=MY)).
- **Complaints.** Reviews are about core banking (crashes after Android 17 updates, Secure2u, transfers), not the tracker. "Tabung spams 10 times for RM0.13 per day" (CuteDragon420, 1 star, MY, Dec 2026). The absence of Expenses-feature reviews suggests low engagement with it (inferred).

### Malaysia: Touch 'n Go eWallet (GOfinance)
- **One-liner.** Malaysia's dominant e-wallet, with a GOfinance hub that includes a cash-flow and expense tracker.
- **Metrics.** "more than 26 million verified users", "13.5 million Malaysians actively using the app every month" ([Marketing-Interactive, Jun 2026](https://www.marketing-interactive.com/has-tng-ewallet-evolved-beyond-a-payments-app)). Play 10M+ (39.29M), 4.8 from 1.03M reviews.
- **Feature.** GOfinance launched Jul 2024: "The expense tracking tool helps users budget their spending, providing valuable insights into their financial habits" ([Lowyat, Jul 2024](https://www.lowyat.net/2024/326118/tng-ewallet-gains-new-gofinance-feature/)). It sees only in-wallet spending (inferred: no evidence it imports bank or other wallet data).
- **Complaint.** "paying via QR code has become noticeably slow" (Play, Dec 2026).

### Malaysia in general
- StashAway's Nov 2026 guide lists no Malaysian-built independent tracker. Its picks are Money Manager, MAE, Wallet, Spendee, Goodbudget, Toshl and Google Sheets. It warns a large global bank count "doesn't guarantee reliable Maybank, CIMB, Public Bank or RHB connections", that Goodbudget's "bank synchronisation only works with US banks", and that manual entry works for "cash, FPX and DuitNow QR payments, but forgotten records make totals look more complete than they are" ([StashAway MY](https://www.stashaway.my/r/best-free-expense-tracker-budgeting-apps-malaysia)).
- A web search found SMS-parsing trackers for India (Axio/Walnut, Koshly, Trackk) but no Malaysian bank SMS or notification parser (search, Dec 2026). Malaysian banks largely use app push and Secure2u rather than SMS for alerts (inferred), so an SMS approach would not port directly.

---

## 3. How these apps solve "no bank sync"

| Technique | Who does it | Evidence of value or pain |
|---|---|---|
| Few-tap manual entry and calculator | Money Manager (bookmarks, calculator), Toshl ("4 taps"), Monee (amount, category, note) | Money Manager has the most installs (23.4M) with zero bank sync. Monee is rated 5.0. |
| Home-screen widgets for one-tap logging | Spendee, Money Manager, Money Lover | "widget that allows me to go straight into keying new entry" (Money Manager, SG). "amazing widgets" (Money Lover, AU, Oct 2023). Money Lover users still ask for a budget widget (Play, Dec 2026). |
| Receipt scanning (AI OCR) | Spendee | Shipped, but put behind paywall. A user saw only "SCAN RECEIPT button... which asked you for subscription" (SG, Sep 2026). Money Lover users asked for it (MY, Aug 2020). |
| Payment-notification capture | Spendee (Google Wallet payments auto-logged) | New in 2026. No user evidence yet. |
| SMS parsing | Indian apps only (Axio, Koshly) | Nothing found for Malaysia. |
| Bundled tracking inside the payment rail | MAE (Maybank cards and QR), TnG (GOfinance) | Automatic, but only for that bank or wallet. Cash and other rails are manual. |
| Bank statement or CSV import | Money Lover, Toshl, Monee | Batch catch-up rather than daily capture. |
| Paid bank-feed add-on | Money Lover Linked Wallet, Wallet, Spendee, Toshl Medici | Most-cited failure: sync breaks, misses days, or doesn't cover the user's bank. |

---

## 4. Manual-entry fatigue: what users say

- **It is the stated churn reason.** "strong for two weeks, then a pile of uncategorised transactions I never wanted to open again" (Frederick Smith, [Product Hunt](https://www.producthunt.com/p/spendalyst/why-did-you-quit-your-last-budgeting-app), 2026). "the tool slowly turned into a chore, and one day I just... stopped opening it" ([Product Hunt](https://www.producthunt.com/p/general/what-s-the-money-app-you-rage-quit-and-what-finally-did-it)). "They stop because the workflow eventually starts feeling like effort" (Divesh Sankhla, [Product Hunt](https://www.producthunt.com/p/vitmora/why-do-most-people-stop-using-expense-tracking-apps-after-a-few-weeks)).
- **Memory, not typing, is the failure.** "having to remember to input manually everyday" (Toshl, US). StashAway: "forgotten records make totals look more complete than they are".
- **Some users want the friction.** "The manual entry helps me plan and manage my money" (Toshl, US). "Everything is pretty much manual which I like since I can control everything" (Toshl, US, Apr 2021). Wallet users manually enter to "catch any ghost charges".
- **Paid sync often disappoints more than manual.** Across Money Lover, Spendee, Wallet and Toshl, the harshest 1-star reviews come from people who paid for sync that failed (section 2). Users then fall back to manual entry, now resentful.
- **Subscriptions and paywalls are the second churn driver.** Splitwise daily caps, Money Lover locking history, Spendee locking entry behind the scanner. Monee and Tricount market "free, no limits" as the feature.

---

## 5. Gaps and opportunities

1. **Capture for Malaysian rails without bank APIs.** No app reads Malaysian bank push notifications, DuitNow QR receipts or TnG history into one ledger. MAE and TnG each track only their own rail. An Android notification listener plus share-sheet capture of DuitNow/TnG receipt screens could cover most student spending (inferred).
2. **Reminder-led capture, not just fast forms.** Fatigue is about forgetting. A daily 10-second "confirm today" prompt with smart defaults (last merchant, usual amount) targets the actual failure (inferred from the reviews above).
3. **Free shared ledgers for housemates.** Splitwise's daily cap pushes students away. Tricount is free but has no personal budgeting. Monee shows a combined personal plus flatmate ledger can rate 5.0. A student product joining personal tracking with house splits (rent, utilities, groceries) fills a gap.
4. **Receipt capture for Malaysian tax relief.** Money Manager users ask for receipt images "to make a tax relief claim". No tracker here markets LHDN relief categories (inferred).
5. **Never paywall entry or history.** The loudest anger is when previously free logging or history gets locked. Monetise on insights or exports, keep capture free.
6. **Honest scope on sync.** Users trust manual more than broken sync. Better to say "we don't sync your bank" and be excellent at capture than sell an unreliable feed.
7. **Seedly's exit is a warning.** Standalone SEA trackers struggle to earn. Plan revenue beyond subscriptions (for example referrals or a bank or e-wallet partnership, as Tricount found with bunq).
