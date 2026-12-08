# Synthesis: expense-tracking vertical (FIT3134 Assessment 1)

Compiled 7 Dec 2026 from research files 01-12 in this folder and six survey interviews (Surveys/).
Every number below is cited in the source file named in brackets. Open that file for the URL before
putting a number on the slide.

## 1. The problem, as the evidence frames it

**Young Malaysians' money moves through 3-5 places (bank card, Touch 'n Go, ShopeePay, GrabPay, MAE),
each place only tracks its own slice and miscategorises much of it as "Others", and manual tracking
collapses within weeks. So nobody can see where their money actually goes.**

Evidence chain:
- Fragmentation is real and growing: Malaysia did 18.4B e-payments in 2025 (538 per person, +25%), DuitNow QR doubled to 3B [11]. 3-5 places per person is inferred, no survey counts it [11].
- Provider trackers are siloed: MAE sees Maybank only, TNG GOfinance sees in-wallet spend only [06, 11]. Interviewees confirm both (section 3).
- Manual tracking fails: users describe "strong for two weeks, then a pile of uncategorised transactions" [06]. Lapse-and-never-catch-up is the top habit killer across 6,800 coded reviews and posts [08]. "Too time-consuming" is the #1 reason people don't budget (34%, US) [07].
- Finance apps keep about 2% of installers at day 30 [07].
- Youth stakes: Malaysians aged 30 and under saw bankruptcies rise nearly 60% (Jan-Sep 2025); young people make almost 40% of BNPL transactions; BNM found financial knowledge rose to 62.9% while behaviour stayed flat [11].

## 2. What the global market teaches

| Lesson | Evidence |
|---|---|
| Free, ad/referral-funded trackers die | Mint shut Mar 2024 (3.6M MAU); Pocketbook (AU, ~800K users) and MoneyBrilliant shut 2022; Seedly (SG) app shut Dec 2025; Raiz MY shut Sep 2024 [04, 05, 06, 11] |
| Paid, focused trackers survive | Monarch ~$100M ARR, 1M+ members (Oct 2026); Copilot profitable since 2023, 100k+ subs [01, 02] |
| Bank sync is both the moat and the #1 complaint | Sync breaks in 13% of negative reviews, 25% for PocketGuard/Wallet [08]; Monarch and Copilot churn is mostly sync decay [01, 02] |
| You can win without bank sync | Money Manager (Korea): 23.4M installs, 4.8 rating, zero sync, fast manual entry [06] |
| Price is the biggest complaint theme | 13-18% of negative reviews; "paying to save money" irony [08] |
| Personality drives engagement, but don't copy Cleo's model | Cleo: 9M+ users, ~62% of 2025 revenue from cash-advance fees, $17M FTC settlement [03] |
| "AI chat about your money" is no longer ownable | ChatGPT added bank linking May 2026, 200M+ monthly money questions. But US-only [10] |
| Categorisation that learns from corrections is the valued feature | Copilot's per-user model claims to halve re-categorisation [02]; Monarch AI categorisation complaints spiked Apr-May 2026 [08] |

## 3. Survey (n=6, Monash Malaysia, Dec 2026). Supplementary, not conclusive

| # | Tracks? | Key signal |
|---|---|---|
| P1 | No, "simply I don't have a lot" | Would track once earning. Would "build an AI agent" because "writing manually takes my time". Not worried about data privacy |
| P2 | Monthly lump-sum threshold, in head | Uses TNG pie chart but "sometimes a bit unreliable"; "a huge part of it, it's always Others" because merchants don't self-categorise. Spends across TNG, Shopee and others. Rigid tracking "will stress me out". **Security worry**: one dashboard for everything is "practical but it's not safe" |
| P3 | Only for big purchases (RM3-4K gadgets) | Memorises daily spend; would track when expenses grow |
| P4 | Tried budgets and manual tracking, "so hard to keep consistent" | Wants auto-tracking from TNG notifications with auto-categorising. Wants "simplicity... something you can stick with". Would pay RM5-10/month "like my Spotify". Accountability (living with family) helped |
| P5 | Separate savings account, pays self first | Doesn't track beyond that |
| P6 | Used Maybank's AI categorisation | "wasn't very accurate", lumped things into one category. **Forgotten subscriptions**: "subscribe thinking it's just for one month... forget... end up paying for one year". Prefers one-time payment, RM5/month OK, RM20 too much |

Reading it honestly:
- 3 of 6 don't feel the need. Low money and "I know roughly" are the reasons. That is a real segment risk: the pain appears with income, so first-jobbers may be a better early target than current students (consistent with [09]: 25-34s budget most in AU).
- The two who want a tool want the same thing: automatic capture across wallets, accurate categories, very simple. That matches the global user voice [08].
- P2's security concern echoes the privacy theme found on Reddit/HN [08].
- WTP of RM5-10/month matches Pocket Clear (RM4.90/mo) and sits under Money Manager (RM10.90/mo) [06, 11].

Ethics note: in Survey 2 the participant only learned near the end that it was recorded ("Oh you were recording?"). Get their consent before quoting it on the slide, or rely on the other five.

## 4. Recommended slide line-up

**Selected startup: Monarch Money.** One-liner: *"Monarch puts every bank, card and investment account in one app so you can see where your money goes and plan it, alone or with a partner."*
Why Monarch: strongest numbers for criterion 2c, a clean founder story (Mint's first PM fixing Mint's business model) and its core promise "everything in one place" is exactly the gap in Malaysia. Copilot is the alternative if you want "AI categorisation that learns" as the key feature.

| Slot | Player | Problem / solution | User vs customer | Key feature, measurable value |
|---|---|---|---|---|
| Global | Monarch (US) [01] | Accounts scattered across institutions; Mint died. Aggregates all accounts, subscription-only, no ads | Users: households and couples; payer: same user, US$99.99/yr, partner free | All-accounts dashboard: ~$100M ARR, 1M+ members (Oct 2026); subscribers 20x in the year after Mint's shutdown notice; 4.9 iOS from 122K ratings |
| Regional | Money Lover (Vietnam) [06] | Founder couldn't find a phone tool to log daily expenses. Fast manual entry plus wallets plus optional bank linking | Mass-market SEA smartphone users; payers buy premium/linking (RM99.90 lifetime; linking RM8.90-12.90/mo) | Fast entry plus predictive budgets: "10M+ users", 8.9M Play installs, 4.5 from 208K; Asia's first card-linking PFM. Weak spot: paid sync breaks, "lifetime" revoked |
| Local | MAE by Maybank, Expenses feature [11] | Maybank customers want to see spend. Auto-categorised spend summary in the bank app | Users: Maybank customers incl. students; payer: none (bank funds it to retain deposits) | Reach: 14.0M Play installs, 4.27 from 126K; used by 53% of e-wallet users (Ipsos Apr 2026, up from 44% in Dec 2025). No Expenses-only figure published; Tabung goal savings: ~8M created (Maybank, Oct 2025) [12]. Weakness: Maybank-only, categories can't be edited |

Alternates: Ryt Bank for local (1.2M customers in ~7 months, Ryt AI users return ~2x) [11]; Cleo for global if the pitch leans on personality and Gen Z [03]; Copilot for global if the pitch leans on categorisation [02]. MAE vs Ryt in depth (Tabung numbers, our review coding, why MAE stays local): [12].

## 5. White space for your solution (ranked by evidence strength)

1. **One ledger across bank + e-wallets for Malaysians.** Nobody does it today [11]. Window closes as BNM open finance forces big banks (2028) and big e-wallets (2029) to show other providers in-app [11].
2. **Capture without bank APIs.** Android notification listener (works, but breaks on alert format changes), forwarded e-statements/receipts (Finory proves it locally, 4.7 rating), share-sheet/screenshot OCR. SMS is not viable; iOS can't read other apps' notifications (unverified) [11].
3. **Categories that are right, and learn from one correction.** Kills the "Others" bucket P2 and P6 hit [02, 08].
4. **Forgiving by design.** Easy catch-up after a lapse, no lockout, 1-tap daily nudge. Addresses the #1 habit killer [08].
5. **Subscription and recurring-charge detector.** P6's pain; Rocket Money built a $1.275B exit around it [04].
6. **Visible security.** Read-only, no stored banking credentials, local-first or on-device categorisation, clear data promise. Answers P2 and the privacy theme [08, 05].
7. **Fair pricing.** RM5-10/mo or a one-time unlock, never paywall entry or history [06, 08, 11].
8. **Shared costs with housemates.** Splitwise's free cap is its top complaint; Tricount wins on "free, no limits" [06].

Avoid: generic AI chat (ChatGPT owns it [10]), lending/cash advances (Cleo's regulatory path [03]), free-forever ad model (graveyard above).

## 6. Evidence gaps still open
- Reddit coverage is partial (blocked for automated tools). r/MalaysianPF and Lowyat threads should be checked by hand.
- No survey counts accounts/wallets per young Malaysian. Your own survey could add this one question.
- BNM open finance policy PDF was not opened (404); scope rests on search summaries [11].
- Monarch $100M ARR / 1M members is reported via Dealroom/ARR Club, not the original release [01].
