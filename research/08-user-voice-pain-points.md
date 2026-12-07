# 08. Cross-app user voice: pain-point taxonomy, "what made it stick", top unmet needs

Collected 7 Dec 2026. Covers YNAB, Monarch, Copilot, Rocket Money, PocketGuard, EveryDollar, Quicken Simplifi, Goodbudget, Spendee, Wallet (BudgetBakers), Money Manager (Realbyte), and the Australian apps Frollo, WeMoney and Up.

## TL;DR

- **Bank sync breaking is the most common functional complaint, and it causes most of the others.** It appears in 13% of all negative reviews (keyword-coded, about 94% precision on a hand check), 25% for PocketGuard and Wallet, and 12% of Hacker News comments. When sync breaks, users fall back to manual entry ("90% of my financial transactions have to be manually entered"), the numbers stop being trustworthy, and they cancel.
- **Price is the biggest single theme in negative reviews.** It appears in 18% (about 70% precision, so roughly 13% genuinely about price). The sharpest form is the irony of paying to save: "I was paying more for budgeting software than I spend on some of the categories I'm budgeting." Non-US users pay full price for sync they cannot use.
- **Wrong auto-categorisation is getting worse, not better, at the AI-forward apps.** Monarch's subreddit in Apr to May 2026 has a run of posts such as "Automatic categorization keeps getting worse" (118 upvotes) and "my $1800 Chipotle shipping order" (270 upvotes).
- **The real killer is the lapse, more than any one feature.** People fall behind and then face an exponentially growing catch-up job ("the time it takes increases EXPONENTIALLY"), sometimes with an app that locks them out (EveryDollar's Nov 2026 "Month Close" backlash). Guilt and avoidance show up rarely in reviews (1%) because people who avoid the app stop reviewing it. On Reddit the theme is vivid.
- **People who succeed share a pattern.** They follow a method (envelope or zero-based), keep a short ritual of a few minutes a day or week, get an early visible win, and often have a partner. Some deliberately choose manual entry because the friction makes spending feel real.
- **Top unmet need.** Users want a tracker that stays correct without babysitting, forgives lapses, tells them what to do next, and costs little. No app in this corpus delivers all four.

## 1. Method and corpus

| Source | What was pulled | n | Date range | Notes |
|---|---|---|---|---|
| Google Play reviews | 600 newest English reviews per app for 9 apps (US store), via `google-play-scraper` | 5,400 | 2018 to Dec 2026 (most 2025 to 26) | Goodbudget and PocketGuard reach back years. The others cover the last 3 to 15 months. |
| Apple App Store reviews | Most-recent RSS feed, page 1 only (Apple returned empty pages after page 1, likely throttling) | 250 (YNAB, Copilot, EveryDollar, Goodbudget, Frollo AU) | Oct 2025 to Dec 2026 | Monarch, Rocket Money, WeMoney, Spendee, Wallet and Money Manager iOS feeds came back empty. |
| Reddit | Full post text via the PullPush archive API for "bank sync" and "categorization" searches in r/ynab, r/MonarchMoney, r/CopilotMoney, r/AusFinance, r/personalfinance and r/povertyfinance | 714 posts | 2014 to 2026 | PullPush then returned HTTP 429 with a notice that it does not serve agents, so collection stopped there. Reddit itself blocks automated fetching. r/Frugal, r/budget and r/iosapps were **not** covered. Reddit quotes below are verbatim from the archived text and linked by permalink. |
| Hacker News | Every comment in 9 "what do you use / how do you budget" threads, via the Algolia API ([13700185](https://news.ycombinator.com/item?id=13700185), [17313073](https://news.ycombinator.com/item?id=17313073), [22899748](https://news.ycombinator.com/item?id=22899748), [24501257](https://news.ycombinator.com/item?id=24501257), [30052504](https://news.ycombinator.com/item?id=30052504), [36674866](https://news.ycombinator.com/item?id=36674866), [38149401](https://news.ycombinator.com/item?id=38149401), [39275231](https://news.ycombinator.com/item?id=39275231), [50080275](https://news.ycombinator.com/item?id=50080275)) | 412 comments | 2017 to Oct 2026 | These threads are unprompted, so they are the most neutral frequency source here. |
| Trustpilot | Monarch, YNAB, Rocket Money, PocketGuard, WeMoney (AU), Frollo (AU), Copilot | Page 1 of each | 2023 to Nov 2026 | Copilot has 0 reviews. Frollo has 3. |

**Reproducible.** The collection and coding scripts are in [`08-user-voice-tools/`](08-user-voice-tools/). `collect_reviews.py` pulls the store reviews and `code.py` applies the regex taxonomy and prints the tables below. `sample.py` draws random hits per code for precision checks. Rerun them to refresh the numbers.

**App rating context** (store listings, accessed 7 Dec 2026)

| App | Apple rating (count, store) | Google Play rating (count, installs) |
|---|---|---|
| YNAB | 4.79 (62,416, US); 4.56 (1,450, AU) | 4.62 (25,603; 1M+) |
| Monarch | 4.89 (121,742, US) | 4.75 (27,208; 1M+) |
| Copilot | 4.75 (31,291, US) | iOS/Mac/web only |
| Rocket Money | 4.47 (413,702, US) | 4.48 (142,766; 10M+) |
| EveryDollar | 4.73 (84,298, US) | n/a |
| WeMoney (AU) | 4.54 (5,499, AU) | n/a |
| Frollo (AU) | 3.82 (1,114, AU) | n/a |
| Up (AU bank) | 4.86 (64,268, AU) | n/a |
| Goodbudget | n/a | 3.14 (19,227; 1M+) |
| Spendee | n/a | 3.95 (64,764; 1M+) |
| Wallet (BudgetBakers) | n/a | 4.62 (390,066; 10M+) |
| Money Manager (Realbyte) | n/a | 4.62 (470,954; 10M+) |
| Quicken Simplifi | n/a | 4.46 (5,155; 500k+) |

Sources: `itunes.apple.com/lookup` for each app ID, and the Play listing for each package ID, both pulled live.

High aggregate ratings sit alongside harsh negative reviews. Users love these apps when they work and churn when the data breaks. The ratings measure the happy path.

## 2. Frequency signal

### 2a. Negative app-store reviews (3 stars or fewer, n = 2,511 of 5,650), keyword-coded

A review can hit several codes. Cells show the % of that app's negative reviews.

| Pain point | All (n, %) | Copilot | EveryDollar | Frollo | Goodbudget | Monarch | Money Mgr | PocketGuard | Simplifi | Rocket | Spendee | Wallet | YNAB |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| n negative reviews | 2,511 | 22 | 28 | 24 | 343 | 262 | 60 | 306 | 362 | 285 | 357 | 136 | 326 |
| P1 Bank sync breaks | 315 (13%) | 9% | 7% | 8% | 12% | 15% | 2% | **25%** | 15% | 5% | 5% | **25%** | 9% |
| P2 Wrong categorisation | 54 (2%) | 5% | 4% | 8% | 1% | 3% | 0% | 2% | 5% | 0% | 1% | 2% | 2% |
| P3 Manual-entry fatigue | 31 (1%) | 0% | 0% | 0% | 1% | 1% | 2% | 2% | 1% | 1% | 0% | 4% | 1% |
| P4 Price / paying-to-save | **460 (18%)** | 14% | 14% | 0% | 9% | 24% | 8% | 21% | 20% | **28%** | 13% | 19% | 20% |
| P5 Privacy / trust | 29 (1%) | 0% | 0% | 4% | 0% | 3% | 3% | 1% | 1% | 1% | 2% | 1% | 0% |
| P6 Guilt / avoidance / lapse | 27 (1%) | 0% | 4% | 4% | 1% | 1% | 0% | 1% | 1% | 0% | 1% | 1% | 2% |
| P7 Too complex | 125 (5%) | 9% | 11% | 8% | 8% | 3% | 2% | 3% | 6% | 1% | 4% | 3% | **11%** |
| P8 No couples / shared | 45 (2%) | 5% | 11% | 4% | 4% | 2% | 0% | 2% | 2% | 0% | 1% | 0% | 1% |
| P9 No cash / multi-currency | 27 (1%) | 0% | 0% | 0% | 0% | 0% | 2% | 1% | 0% | 0% | 4% | 4% | 1% |
| P10 "What happened, not what to do" | 27 (1%) | 0% | 7% | 0% | 0% | 2% | 0% | 3% | 1% | 0% | 0% | 1% | 1% |
| (extra) Bugs / crashes / data loss | 264 (11%) | 9% | 11% | 21% | 9% | 5% | 3% | 7% | 10% | 4% | **33%** | 7% | 4% |
| (extra) Customer support | 117 (5%) | 5% | 14% | 4% | 2% | 3% | 2% | 6% | 13% | 2% | 2% | 4% | 4% |

**How far to trust these numbers.**

- **Precision was checked by hand on random samples** (`sample.py`). P1 sync scored about 15 of 16 true hits. P4 price scored about 10 of 14, and its misses were Rocket Money's *subscription-cancelling feature* matching "subscription". P2 categorisation scored about 4 of 8, with misses on "categorization screen" UI complaints. P5 privacy scored about 1 of 8, because the word "privacy" mostly matched other complaints. Treat P1 and P4 as solid, P2 as rough, and P5 and P6 as unmeasured by this method.
- **Survivor bias caps P5 and P6.** Reviewers installed the app and connected banks. People too wary to connect, or too ashamed to open the app, mostly never review. Reddit and HN carry those themes better (section 3).
- **Sample artefacts.** Spendee's 33% bugs share comes from a botched Aug 2026 redesign, so it is an event spike, not a baseline. EveryDollar's iOS sample (Nov 2026) is dominated by backlash to the "Month Close" feature. Copilot, EveryDollar and Frollo have n of 28 or fewer, so their percentages swing on one or two reviews.

### 2b. Hacker News "what do you use / how do you budget" threads (412 comments)

| Code | Comments | Share |
|---|---|---|
| P1 Bank sync / connection | 49 | 11.9% |
| P8 Partner / spouse / shared | 42 | 10.2% (mostly describes a household setup rather than a complaint; inferred from reading the hits) |
| P4 Price / subscription | 35 | 8.5% |
| P10 Insight / forecast / advice | 18 | 4.4% |
| P2 Categorisation | 17 | 4.1% |
| P5 Privacy / credentials | 14 | 3.4% |
| P7 Complexity | 13 | 3.2% |
| P9 Cash / currency | 13 | 3.2% |
| P3 Manual entry | 12 | 2.9% |
| P6 Guilt / avoidance | 11 | 2.7% |

On HN, privacy runs roughly 3 times its app-review share, and couples come up often as the *normal* use case. Both support the survivor-bias reading above.

## 3. Pain-point taxonomy, with verbatim quotes

Each entry gives the signal, the apps it hits, and the quotes. Play links carry the `reviewId` of the exact review. App Store links point at the app's review list, because the iOS RSS gives no per-review URL.

### P1. Bank sync breaks (rank 1 for functional churn)
**Signal.** 13% of negative reviews (about 94% precision) and 12% of HN comments. The theme also dominates r/MonarchMoney: of 100 archived "bank sync" posts, the top-voted are outage and duplicate threads. **Hits.** PocketGuard, Wallet, Monarch, Simplifi, Goodbudget, YNAB, Copilot, WeMoney (AU). Canadian and non-US users get the worst of it.
- "I realized this morning that 90% of my financial transactions have to be manually entered... I'm logging into SIX financial institutions every few days just to make sure Monarch is updated (spoiler: it's not). I don't know why I keep doing this." (r/MonarchMoney, Nov 2025, [link](https://www.reddit.com/r/MonarchMoney/comments/1p249re/so_frustrated_a_rant/))
- "accounts are dropped and are required to reconnect regularly, minimizing the apps core utility and convenience. I paid for a year subscription but won't renew." (Monarch, Google Play 2★, Sep 2026, [link](https://play.google.com/store/apps/details?id=com.monarchmoney.mobile&reviewId=eeef215f-ea07-4f62-a958-a05f6b96ef7b))
- "Bank sync stopped working several months into an annual subscription. YNAB refuses to refund even a prorated portion." (YNAB, Google Play 1★, Feb 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=2ea6c477-ff54-4aa8-8d1c-e7c1caab9a59))
- "The bank keeps disconnecting and lost my history of transactions for the last 2 years and half." (Wallet, Google Play 1★, Sep 2026, [link](https://play.google.com/store/apps/details?id=com.droid4you.application.wallet&reviewId=39288a0b-f95b-4b12-92a4-8ac7f0ee1fad))
- "The idea of these apps for me are to save me time, but I'm finding Simplifi takes so much time to make work." (r/personalfinance, Jan 2026, [link](https://www.reddit.com/r/personalfinance/comments/1q51njj/best_personal_finance_app/))
- "Bottom line until we have an open banking standard where banks must provide APIs to third parties... this is always going to be a big challenge." (r/MonarchMoney, Jun 2026, [link](https://www.reddit.com/r/MonarchMoney/comments/1ubxtcl/the_problem_is_plaid_finicity_and_mx/))
- AU: "the account verification process and financial institution connection keeps breaking." (WeMoney, Trustpilot, Apr 2024, [link](https://au.trustpilot.com/review/wemoney.com.au)) Also: "Takes hours and hours to sync and support makes excuses." (WeMoney, Trustpilot, Jan 2025, same page)

**Downstream effect.** Broken sync produces duplicate transactions, which destroy trust in the numbers. "there are so many weird duplicate transactions that have led to our balances being almost $1,000 out of sync with reality" (r/ynab, Jan 2026, 189 upvotes, [link](https://www.reddit.com/r/ynab/comments/1q3xmlz/another_cautionary_tale/)). Monarch staff posted an official response about "disappearing transactions" after "numerous posts and support tickets" (r/MonarchMoney, Mar 2026, [link](https://www.reddit.com/r/MonarchMoney/comments/1rxauwx/an_update_on_missing_posted_transactions/)).

### P2. Wrong auto-categorisation
**Signal.** 2% of negative reviews (rough precision), 4% of HN. A recurring cluster on r/MonarchMoney in Apr to May 2026, with 5 threads of 18 to 270 upvotes each. **Hits.** Monarch (got worse as AI features were added), YNAB, Simplifi, Copilot, Frollo (AU), and MoneyBrilliant and PocketSmith (AU, older posts).
- "the merchant got automatically relabeled to Chipotle for some reason, which was then automatically categorized as Postage and Shipping. Ah, yes, my $1800 Chipotle shipping order." (r/MonarchMoney, May 2026, 270 upvotes, [link](https://www.reddit.com/r/MonarchMoney/comments/1t68dvk/this_transaction_got_miscategorized_in_multiple/))
- "as they've added more AI features the automatic categorization keeps getting less and less intelligent." (r/MonarchMoney, May 2026, 118 upvotes, [link](https://www.reddit.com/r/MonarchMoney/comments/1tch4tb/automatic_categorization_keeps_getting_worse/))
- "I should not have to babysit the app this much after I've been using it for months." (r/MonarchMoney, Apr 2026, [link](https://www.reddit.com/r/MonarchMoney/comments/1sqshhh/im_doing_so_much_manual_correcting/))
- "YNAB's automatic categorization is extraordinarily bad." (r/ynab, May 2026, [link](https://www.reddit.com/r/ynab/comments/1t8dbxt/ynabs_automatic_categorization_is_extraordinarily/))
- "Their 'AI' would lose a battle of wits with 'clippy' from office 95 in terms of how poorly it categorizes repeated transactions." (Quicken Simplifi, Google Play 2★, Jul 2026, [link](https://play.google.com/store/apps/details?id=com.quicken.acme&reviewId=8d7c7eee-ec52-45e1-851a-ec84c2340f0b))
- AU: "it obviously uses hard coded keywords to categorise transactions with very poor 'matching' logic... every internal btransaction to and from that account is incorrectly flagged as a Latitude Go MasterCard payment." (Frollo, App Store AU 3★, Jan 2026, [link](https://apps.apple.com/au/app/id1179563005?see-all=reviews)) Also: "Categorisation rules never worked properly, requiring endless manual re-categorisation." (Frollo, Trustpilot, Mar 2025, [link](https://au.trustpilot.com/review/frollo.com.au))
- AU: "each one here has limited utility either sync issues, limited budget categories, a shitty 'AI' that miscategorises items." (r/AusFinance, May 2023, [link](https://www.reddit.com/r/AusFinance/comments/13usn8w/are_there_any_personal_budgeting_apps_that_are/))

### P3. Manual-entry fatigue
**Signal.** Low as a standalone keyword (1%), but it appears mostly as a *consequence* of P1. In the sampled reviews, sync failure is almost always the reason people are typing. **Hits.** Goodbudget (manual by design), YNAB, Wallet, PocketGuard, Monarch.
- "I hate that I now spend at least an hour every week to manually enter transactions. The app price is getting too high now." (YNAB, Google Play 2★, Aug 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=fc0b217d-83dc-429c-994a-6820249c7626))
- "without bank syncing I can't use it. We simply have too many transactions to keep up with to do them manually." (Goodbudget, Google Play 3★, Oct 2022, [link](https://play.google.com/store/apps/details?id=com.dayspringtech.envelopes&reviewId=901e79e5-d6cb-459b-a7b6-aef95ee9af2d))
- "You have to manually approve every expense which is time consuming... you have to really dedicate yourself to this app." (YNAB, Google Play 2★, Dec 2025, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=e2f18f17-22dd-4f35-a64c-770f67719cef))
- "My wife and I had a baby about two years ago... We've tried YNAB, Excel, Truebill, and I feel like I spend a lot of time doing paperwork and don't get much out of it." (HN, Jan 2022, [link](https://news.ycombinator.com/item?id=30052504))

**Counter-signal.** Some committed users *want* manual entry (see section 4). The pain is entry that is forced and adds no value, not entry as such.

### P4. Subscription price, and the irony of paying to save
**Signal.** The largest share of negative reviews: 18% raw, about 13% after correcting for precision. 8.5% of HN. Three sub-themes: (a) the price is too high for what you get, (b) trial and auto-renew traps, (c) non-US users paying full price for sync that does not work in their country. **Hits.** Rocket Money (28%), Monarch (24%; the new "Plus" tier caused backlash in Apr 2026), YNAB (20%), PocketGuard, Simplifi, Copilot.
- "Canceled YNAB about eight months ago when the price hit $109 a year... Felt like I was paying more for budgeting software than I spend on some of the categories I'm budgeting." (r/ynab, May 2026, [link](https://www.reddit.com/r/ynab/comments/1tfc736/tried_to_leave_ynab_for_actual_budget_went_back/))
- "YNAB just worked for me but unfortunately I have to prioritize putting food on the table." (r/ynab, Oct 2025, 151 upvotes, Canadian in Korea, no sync, [link](https://www.reddit.com/r/ynab/comments/1okioto/its_great_but_its_goodbye/))
- "I would like to propose a new YNAB subscription tier - one without the bank sync capability... I am paying for something I cannot use." (r/ynab, Sep 2025, Hungary, [link](https://www.reddit.com/r/ynab/comments/1nltlfz/suggestion_subscription_tier_without_bank_sync/))
- "they make it so hard to cancel your subscription once the free trial runs out! You almost need a Rocket Money for Rocket Money." (Rocket Money, Google Play 1★, Oct 2026, [link](https://play.google.com/store/apps/details?id=com.truebill&reviewId=9f52cc88-30fc-4f65-9539-22c90fedb663))
- "Half as good as Mint was, now 4x the price!" (Quicken Simplifi, Google Play 2★, Jul 2026, [link](https://play.google.com/store/apps/details?id=com.quicken.acme&reviewId=8d7c7eee-ec52-45e1-851a-ec84c2340f0b))
- "When a software company introduces a higher tier and concentrates new feature development there, Core subscribers are being told the product they paid for is complete." (r/MonarchMoney, Apr 2026, 86 upvotes, [link](https://www.reddit.com/r/MonarchMoney/comments/1ss59eg/another_post_about_monarch_plus/))
- "100$ a year and no duo support?... What's the point of me seeing balances that are 3 weeks old?" (Copilot, App Store US 1★, Nov 2026, [link](https://apps.apple.com/us/app/id1447330651?see-all=reviews))
- AU: "YNAB is exorbitantly expensive here." (r/AusFinance, May 2023, [link](https://www.reddit.com/r/AusFinance/comments/13usn8w/are_there_any_personal_budgeting_apps_that_are/))
- "DO NOT SIGN UP FOR THE FREE TRIAL." (Rocket Money, Trustpilot 1★, Nov 2026, [link](https://www.trustpilot.com/review/rocketmoney.com))

### P5. Privacy and trust in connecting bank accounts
**Signal.** It barely registers in reviews (survivor bias), at 3.4% of HN, and sits underneath many "which app" threads. In Australia the fear has a regulatory twist: CDR consent expiry can delete history. **Hits.** Every aggregator (Plaid/MX/Finicity in the US, Yodlee and CDR in AU), Rocket Money, Monarch.
- "wouldn't I just be giving away my internet banking details to some third party? 1. banks forbid this in their terms 2. it doesn't sound safe, no matter how big the company you're trusting." (r/AusFinance, Jul 2018, [link](https://www.reddit.com/r/AusFinance/comments/8xnouj/syncing_bank_accounts_with_apps_like/))
- "If someone actually gets into my account and steals money, is the bank going to turn around and say 'well you shared access with a third party app so that's on you'?" (r/ynab, Jul 2026, [link](https://www.reddit.com/r/ynab/comments/1um41fs/did_linking_ynab_to_td_and_wealthsimple_mess_up/))
- "I find it hard to trust any cloud solution that is allowed access to my bank account info (e.g., Mint), but it's hard to deny the convenience and reporting capability." (HN, Jun 2018, [link](https://news.ycombinator.com/item?id=17313073))
- "Storing banking credential to 3rd party is something I never do... I build habit of entering transactions manualy via mobile app." (HN, Jun 2018, [link](https://news.ycombinator.com/item?id=17321135))
- "Answers to questions about security and privacy are vague and shifty." (Monarch, Google Play 2★, Nov 2026, [link](https://play.google.com/store/apps/details?id=com.monarchmoney.mobile&reviewId=1d61a064-890d-4c78-80a2-84c5876253b3))
- "I am left hoping the banking information I entered during setup stays secure." (Rocket Money, Trustpilot 1★, Nov 2026, [link](https://www.trustpilot.com/review/rocketmoney.com))
- AU: "They automatically deleted my data due to an expired CDR... It's my data, and the decision to delete it should be mine alone." (Frollo, Trustpilot, Mar 2025, [link](https://au.trustpilot.com/review/frollo.com.au))
- Supply-side signal: a Show HN for a local-only budgeting app (no account, no analytics) reached 122 points in Oct 2026 ([link](https://news.ycombinator.com/item?id=50080275)).

### P6. Guilt, shame, avoidance, and the lapse spiral
**Signal.** About 1% of reviews (unmeasurable there), but the most consequential theme in long-form Reddit posts. The pattern: life gets busy, the user skips a few weeks, catching up becomes an exponential chore, they feel guilty, and they abandon the app. Apps that punish lapses accelerate this. **Hits.** YNAB, EveryDollar (Month Close lock), Actual Budget, Monarch.
- "life got busy... before I knew it it had been 5 months since I reconciled everything... the time it takes increases EXPONENTIALLY as you allow mistakes to compile. Sigh. Back to the bank statement mines with me." (r/ynab, Jan 2026, 189 upvotes, [link](https://www.reddit.com/r/ynab/comments/1q3xmlz/another_cautionary_tale/))
- "I let my YNAB practice slip a couple months, then another couple, then tax time came around and I still let it go... I have felt more stress on the money side this year." (r/ynab, Sep 2022, [link](https://www.reddit.com/r/ynab/comments/xo4pcl/so_far_behind_on_ynab_categorization_i_dont_know/))
- "Then life got busy. A few weeks went by where I didn't open it. Came back and felt like I had to reconstruct what was happening... With Actual it was just... silent. Easy to ignore." (r/ynab, May 2026, [link](https://www.reddit.com/r/ynab/comments/1tfc736/tried_to_leave_ynab_for_actual_budget_went_back/))
- "Recently we had a lot of things happen in our family and we got behind on reconciling things. When I logged in to get caught up, I realized they've implemented a new feature that closes the month automatically." (EveryDollar, App Store US 1★, Nov 2026, [link](https://apps.apple.com/us/app/id942571931?see-all=reviews))
- "I would constantly rely on new and more debts and spiral into anxiety and panic attacks." (r/ynab, Nov 2025, before the user found a method that worked, [link](https://www.reddit.com/r/ynab/comments/1p6b5fz/ynab_is_better_than_any_relationship_i_ever_had/))
- "I had tried cutting things before and always quit because it felt arbitrary... what I found was embarrassing but useful." (r/povertyfinance, Apr 2026, [link](https://www.reddit.com/r/povertyfinance/comments/1sdtz9i/i_tracked_every_dollar_i_spent_for_90_days/))
- "you only have to feel guilty when you square up the tracking." (HN, Jan 2022, on why credit-card tracking fails, [link](https://news.ycombinator.com/item?id=30053781))

### P7. Too complex, or a steep learning curve
**Signal.** 5% of negative reviews, 11% for YNAB and EveryDollar. Redesigns that add steps are a big driver in 2025 to 26. **Hits.** YNAB, EveryDollar, Goodbudget, Simplifi, Copilot.
- "if your a busy mum or you work a lot this app is fiddly... I watched videos for help, even joined community groups for advice but found myself exhausted." (YNAB, Google Play 2★, Mar 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=a05c0c92-30b7-4797-8bd8-66f62b82e65b))
- "I don't think I need to watch a ton of tutorial videos just to use the app." (YNAB, Google Play 1★, Oct 2025, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=ebc0d677-ec33-43a4-bd55-b3c20b4fcab5))
- "Clunky nonsense for an app. It's been around 20 years and they still have so many workarounds to simply track where you are spending." (YNAB, App Store US 2★, Dec 2026, [link](https://apps.apple.com/us/app/id1010865877?see-all=reviews))
- "They decided to make a once clean and simply budgeting app into an overcomplicated and at times overwhelming budgeting app." (EveryDollar, App Store US 2★, Nov 2026, [link](https://apps.apple.com/us/app/id942571931?see-all=reviews))
- "Has a learning curve but it has paid for itself many times over." (YNAB, Trustpilot, Nov 2026, [link](https://www.trustpilot.com/review/ynab.com)). Complexity is tolerated once the method clicks.

### P8. No real shared or couples support
**Signal.** 2% of negative reviews, 11% for EveryDollar. On HN, 10% of comments mention a partner, so it is the default context rather than an edge case. The gap: apps offer a *shared login*, not "one joint plan plus two individual views". **Hits.** YNAB, Monarch (family-sharing duplicates), Simplifi, PocketSmith and MoneyBrilliant (AU).
- "It's advertised as being good for groups and couples, but seemingly makes no allowance for the fact that it's 2 people: Yes you need a joint plan but there needs to be better integration with individual plans." (YNAB, Google Play 2★, Jan 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=0aa9e221-77a7-4479-b832-b6ecad318388))
- "My wife and I both use the app on the same budget, she has her own card, I have my own, but the app keeps suggesting whoever last added an expense." (YNAB, Google Play 2★, Jun 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=e9b378c1-5e38-4ff8-b315-69a066266e11))
- "if you use family sharing with shared or linked credit cards, the duplicate transaction bug will make it unusable." (Monarch, Trustpilot, Jul 2026, [link](https://www.trustpilot.com/review/monarchmoney.com))
- "It has a cloud syncing feature so that you and your partner can have your apps in sync. It doesn't need to sync with any bank accounts." (r/povertyfinance, Jan 2021, asking for something that did not exist, [link](https://www.reddit.com/r/povertyfinance/comments/kpo0bs/looking_for_a_simple_free_ios_app_to_track/))
- "I've been tracking my shared expenses with my partner using a Splitwise cash account... I automated this process for myself." (r/ynab, Jun 2025, a user-built workaround, [link](https://www.reddit.com/r/ynab/comments/1ldub9q/tracking_your_partners_expenses_using_splitwise_a/))
- AU: "they kind of suck in how they manage somewhat common functions such as shared expenses. Also their categorization is often wrong." (r/AusFinance, Mar 2019, on MoneyBrilliant and PocketSmith, [link](https://www.reddit.com/r/AusFinance/comments/b7oijg/best_expense_trackermanagement_app/))

### P9. No cash or multi-currency support
**Signal.** A niche (about 1% of reviews, 3% of HN) but severe for the people it hits: expats, migrants and travellers. (Inferred) This is relevant to Monash's large international-student cohort. Wallet, Spendee and PocketSmith market multi-currency. YNAB and PocketGuard do not handle it. **Hits.** YNAB, PocketGuard, Goodbudget, Spendee (regressions).
- "it's quite expensive and lacks basic functionality - namely, support for multiple currencies." (YNAB, Google Play 1★, Sep 2025, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=85d72403-09c0-44fb-acdb-53c66855bb97))
- "it's a budgeting app that sees all other currencies as dollars... perhaps tying location to currency in a world where one can own multiple currencies and change locations is not the approach here." (PocketGuard, Google Play 2★, Jan 2026, [link](https://play.google.com/store/apps/details?id=com.pocketguard.android.app&reviewId=f5b38f5f-9b76-455d-b344-4b14397fbe5a))
- "To add support for multiple currencies (even with manual conversion rates would be fine)." (Goodbudget, Google Play 4★, Feb 2022, [link](https://play.google.com/store/apps/details?id=com.dayspringtech.envelopes&reviewId=1d48032e-fdcb-403b-ae64-e9d21733d67a))
- "it stopped remembering currencies, so I have to reselect for every entry... it takes 10 minutes to add 10 transactions." (Spendee, Google Play 1★, Aug 2026, [link](https://play.google.com/store/apps/details?id=com.cleevio.spendee&reviewId=350c4562-a932-4331-aed3-f055a3c086fc))
- Cash: "I easily forget what I spent money on a single day since I often use cash." (HN, Jul 2023, [link](https://news.ycombinator.com/item?id=36678008))
- Supply-side signal: "Show HN: Lunch Money, a personal budgeting tool with multi-currency support" reached 229 points and 132 comments (HN, Aug 2019, [link](https://news.ycombinator.com/item?id=20811287)).

### P10. Apps say what happened, not what to do next
**Signal.** 1% of reviews and 4% of HN by keyword. Qualitatively it is the framing behind many "I spend a lot of time and don't get much out of it" complaints. Users want forward-looking, point-of-decision help, not a rear-view dashboard. **Hits.** Monarch, Goodbudget, YNAB, Copilot, Mint successors.
- "a balance sheet view is very easy for anyone to pull together themselves in less time than it takes to set up this service. As for spending insights and expense breakdowns, it falls very short of being helpful." (Monarch, Google Play 1★, Jul 2026, [link](https://play.google.com/store/apps/details?id=com.monarchmoney.mobile&reviewId=873721e6-ec90-4afe-8f3e-4ba14785ad54))
- "I really think there needs to be better stats and insights - 'you are spending more on travel than last year'... Something with AI." (Goodbudget, App Store US 3★, Nov 2025, [link](https://apps.apple.com/us/app/id471112395?see-all=reviews))
- "In my opinion budgeting apps conflate accounting with budgeting. Categorizing bank charges is accounting. Spending money then categorizing expenses is a terrible way to budget." (HN, Apr 2020, [link](https://news.ycombinator.com/item?id=22904844))
- "auto-synching... encouraged a pattern where I would only look at my budget periodically, long after the information would have been useful (e.g. in the moment of asking whether I should make a purchase)." (HN, Feb 2024, [link](https://news.ycombinator.com/item?id=39276134))
- "How do you remind yourself to check YNAB before making a purchase?... I find it extremely hard to break the 'money in my pocket means money I can spend' mindset." (r/ynab, Jun 2022, 49 upvotes, [link](https://www.reddit.com/r/ynab/comments/vbjlw4/how_do_you_remind_yourself_to_check_ynab_before/))
- "insights are extremely slow and not very helpful." (Monarch, Google Play 3★, Aug 2026, [link](https://play.google.com/store/apps/details?id=com.monarchmoney.mobile&reviewId=bdbfd194-5138-4ab5-8604-9b000125b4e6))

### Emergent themes the brief's list missed
- **Redesigns that take control away.** Users revolt when an update adds steps or removes freedom. Examples: EveryDollar's Month Close ("It's my budget and my money. I should be able to sort and adjust anything whenever I want.", App Store US 1★, Nov 2026, [link](https://apps.apple.com/us/app/id942571931?see-all=reviews)), YNAB's mobile redesign ("Been using YNAB for over a decade, and the new mobile UI is a disaster.", App Store US 2★, Nov 2026, same review list), and Spendee's Aug 2026 update (33% of its negative reviews mention bugs).
- **The AU and non-US second-class experience.** Canada, Korea, Hungary, Indonesia and Australia users pay US prices for weaker sync. One example: "It's been ages since any material benefit (Australia bank sync?)... User since 2013, time to say farewell." (YNAB, Google Play 3★, Jul 2026, [link](https://play.google.com/store/apps/details?id=com.youneedabudget.evergreen.app&reviewId=fa820273-40db-429e-aad1-7c9c27197d80)). Another: "I pay for the lifetime premium for bank syncing but until this very day the bank in Indonesia is still not supported." (Wallet, Google Play 3★, Sep 2026, [link](https://play.google.com/store/apps/details?id=com.droid4you.application.wallet&reviewId=8b16cd9b-2929-401a-ae28-a149036038ea))
- **Pay-cycle mismatch.** "I currently use WeMoney which is geared for a monthly pay cycle but I'm paid fortnightly." (r/AusFinance, Apr 2021, [link](https://www.reddit.com/r/AusFinance/comments/mlqaqy/budgetmoney_tracking_app_with_fortnightly/)) Also: "No option to make income or bills be bi-weekly either." (EveryDollar, App Store US 1★, Nov 2026, [link](https://apps.apple.com/us/app/id942571931?see-all=reviews)). (Inferred) This matters in AU, where fortnightly pay is common.

## 4. What made it finally stick

These are stories from users who kept tracking for years. Six recurring mechanisms:

| # | Mechanism | Evidence |
|---|---|---|
| S1 | **A method, not just a tracker.** Envelope or zero-based budgeting gives every dollar a job, so the app *plans* forward instead of reporting backward. | "It doesn't just analyze spending it forces you to plan it. I didn't know where to start so I just guessed and then adjusted over time." (YNAB, App Store US 5★, Nov 2026, [link](https://apps.apple.com/us/app/id1010865877?see-all=reviews)). "Knowing what I should be spending (not what I can afford to spend) assured I save ~10% more a year." (Goodbudget, App Store US 5★, Feb 2026, [link](https://apps.apple.com/us/app/id471112395?see-all=reviews)). "it encourages you to look at the money you actually have and allocate it to what it needs to do." (HN, Jun 2018, [link](https://news.ycombinator.com/item?id=17313282)) |
| S2 | **An early, visible win.** Money left before payday, debt going down, a caught error. | "Since the first month with YNAB, I had money left in my bank account (before salary day), and I was sure (so sure) that this wouldn't be possible." (r/ynab, Nov 2025, [link](https://www.reddit.com/r/ynab/comments/1p6b5fz/ynab_is_better_than_any_relationship_i_ever_had/)). "we have paid off almost $39,000 in debt." (YNAB, Trustpilot, Nov 2026, [link](https://www.trustpilot.com/review/ynab.com)). "I even caught an accidental $500 charge and was able to be refunded!" (YNAB, App Store US 5★, Nov 2026, [link](https://apps.apple.com/us/app/id1010865877?see-all=reviews)) |
| S3 | **A tiny, frequent ritual.** A few minutes a day or week, tied to a routine. | "I instead check in on all my accounts for a couple minutes every morning and know exactly where my finances stand." (HN, Feb 2024, [link](https://news.ycombinator.com/item?id=39276190)). "now that its part of my daily tasks it takes a few minutes a day before bed." (HN, Jan 2022, [link](https://news.ycombinator.com/item?id=30063584)). "Reconciliation now takes me literally two seconds." (r/ynab, Jun 2026, [link](https://www.reddit.com/r/ynab/comments/1twxog7/i_look_at_ynab_more_than_social_media/)) |
| S4 | **Deliberate friction: manual entry as awareness.** A real segment *chooses* typing. | "I personally think entering transactions by hand is better, because it makes your spending habits more visceral." (HN, Jun 2018, [link](https://news.ycombinator.com/item?id=17321192)). "Manual entry (I don't want bank sync, I want the friction of typing it in)." (r/ynab, May 2026, [link](https://www.reddit.com/r/ynab/comments/1tfc736/tried_to_leave_ynab_for_actual_budget_went_back/)). "most times I just type in the transaction while the cashier waits for the card to go through." (r/ynab, Nov 2025, [link](https://www.reddit.com/r/ynab/comments/1p6b5fz/ynab_is_better_than_any_relationship_i_ever_had/)) |
| S5 | **A partner and shared accountability.** | "this app has allowed us to stay within our budget and communicating and recording our spending well. This has been such a support for our marriage and has saved us from many arguments!" (Goodbudget, App Store US 5★, Jun 2026, [link](https://apps.apple.com/us/app/id471112395?see-all=reviews)). "My wife and I have been using YNAB for years now and absolutely LOVE it. It's truly been a game changer for us." (HN, Feb 2017, [link](https://news.ycombinator.com/item?id=13703619)) |
| S6 | **The app pulls you back, and the data stays correct.** Notifications and accurate auto-import reduce effort. | "With YNAB the notifications and auto-import kept pulling me back in. With Actual it was just... silent." (r/ynab, May 2026, [link](https://www.reddit.com/r/ynab/comments/1tfc736/tried_to_leave_ynab_for_actual_budget_went_back/)). "It does an amazing job of automatically categorizing everything and I spend very little time resolving any issues, which is critical to me." (Copilot, App Store US 5★, Nov 2026, [link](https://apps.apple.com/us/app/id1447330651?see-all=reviews)) |

There is also an emotional payoff: relief from anxiety, not just savings. "I no longer stress about finances, and I've paid off debt as well as started an emergency fund." (YNAB, App Store US 5★, Nov 2026, [link](https://apps.apple.com/us/app/id1010865877?see-all=reviews)). "every dollar decision was a decision and not a mystery." (YNAB, App Store US 5★, Dec 2026, same list). "I was bankrupt and and now I am the most financially stable person I know." (Goodbudget, App Store US 5★, Feb 2026, [link](https://apps.apple.com/us/app/id471112395?see-all=reviews))

**The tension S4 versus S6 is the key design insight.** Automation lowers effort but weakens awareness ("I would only look at my budget periodically, long after the information would have been useful", [HN](https://news.ycombinator.com/item?id=39276134)). Manual entry builds awareness but collapses when life gets busy (P6). Users who stick find a middle path: data arrives automatically, and a few seconds of conscious confirmation keeps them engaged. YNAB's "approve" step and Copilot's "transaction review" both do this. (Inferred) The ideal is *low-effort, high-awareness* capture.

## 5. Ranked list of top unmet needs (gaps and opportunities)

Ranked by frequency × severity (does it cause churn?) × how poorly current apps serve it. Frequency comes from the tables in section 2. Severity and service level are judgements from the quotes (inferred).

| Rank | Unmet need | Why it ranks here | Who fails it today |
|---|---|---|---|
| 1 | **Numbers you can trust without babysitting.** Sync that holds, no duplicates, and a fallback capture path when it fails (CSV, screenshot or receipt parsing, notification-based capture). In AU, a CDR-native connection that survives consent renewal. | Top functional complaint (13% of negative reviews, 12% of HN). It drives P3 and P6, and is the most-cited reason for not renewing. | Monarch, PocketGuard, Wallet, Simplifi, YNAB (non-US), WeMoney, Frollo |
| 2 | **Lapse-tolerant design.** One-tap "catch me up" after weeks away, no lockouts, no red-ink shaming, and a fresh-start option that keeps history. | It ends long-term habits (189-upvote cautionary tale, EveryDollar Month Close revolt). No app markets this. | YNAB, EveryDollar, Actual, all envelope apps |
| 3 | **Fair pricing that matches value.** A low tier (about A$4 to 5/mo per user ask), no trial traps, and no charging for sync that does not work in your country. | Largest negative-review theme (about 13% after correcting for precision). The "paying to save" irony goes viral on Reddit. | YNAB (US$109/yr), Monarch (Plus tier), Copilot (~US$100/yr), Rocket Money (cancellation friction) |
| 4 | **Forward-looking, point-of-decision guidance.** "Can I afford this now?", "what should I move or cut this week?", rather than monthly pie charts. | Expressed as "lots of work, little payoff". Delivers S1 and S2 (plan forward, early wins) without demanding a methodology course. | Monarch, Copilot, Frollo, WeMoney (all strong on dashboards, weak on next action) |
| 5 | **Categorisation that learns from one correction and explains itself.** | Getting worse at AI-forward apps (Monarch, Apr to May 2026), and AU apps use brittle keyword rules (Frollo). | Monarch, YNAB, Simplifi, Frollo |
| 6 | **Two people, one plan, two views.** Separate logins, a joint budget, private personal spending, and who-paid-what. | Couples are the default user on HN (10% of comments). Current support is a shared password or a buggy family share. | YNAB, Monarch, Simplifi, AU apps |
| 7 | **Privacy you can see.** Read-only CDR access explained in plain words, local or on-device options, and the user owning deletion. | Under-counted in reviews (survivor bias) but blocks adoption for the wary (r/AusFinance, HN). Frollo's CDR deletion shows the AU-specific risk. | Every aggregator-based app |
| 8 | **Simple enough for a busy non-enthusiast.** | 5% of negative reviews, 11% for YNAB. Redesigns are making it worse. | YNAB, EveryDollar |
| 9 | **Cash, multi-currency and fortnightly pay cycles.** | Niche overall but acute for international students, migrants and AU fortnightly earners (inferred relevance for a Monash team). | YNAB, PocketGuard, EveryDollar, WeMoney (monthly-only, 2021 post) |

**What this means for a new entrant (inferred).** The gap is the intersection of needs 1 to 4. Whichever app combines reliable low-effort capture, forgiveness for lapses, a cheap price and next-step guidance owns the "people who quit Mint, YNAB and Frollo" segment. Incumbents compete on dashboards and AI chat, while users complain about trust, effort and price.

## Caveats
- App Store coverage is thin (page 1 RSS only). Monarch, Rocket Money and the AU apps on iOS are represented through Play, Trustpilot and Reddit instead.
- Reddit coverage comes only from "bank sync" and "categorization" searches (714 posts), so other themes on Reddit are surfaced incidentally, not systematically. r/Frugal, r/budget and r/iosapps were not reached after PullPush refused agent traffic.
- Keyword coding is a frequency *signal*, not a measurement. Precision varies from about 94% (sync) to about 12% (privacy), as stated in section 2a.
- Play review links use the `reviewId` parameter. Depending on the device, the Play web page may open on the listing rather than scroll to the review.
