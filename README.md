# FIT3134: expense-tracking vertical

Competitor and user research for Assessment 1 (vertical summary).

**[Open the visual report](https://claude.ai/artifact/BAR7VYppqteR72gbBXqkLo)**. Start here. It covers the problem, key numbers, slide line-up, positioning map, survey, timing window and opportunities.

## Contents

| Path | What it is |
| --- | --- |
| `canvas/vertical-summary-A3-infographic-updated.pdf` | A3 vertical summary, updated infographic (latest; for Moodle) |
| `canvas/vertical-summary-A3-infographic-updated.html` | Source of the updated infographic; print it to PDF at A3 landscape, no margins |
| `script/demo-script.md` | 5-minute talk track for one presenter: a key-points cheat sheet, the full script, likely marker questions and a source for every spoken fact |
| `canvas/vertical-summary-A3-infographic.pdf` | A3 vertical summary, original infographic |
| `canvas/vertical-summary-A3-infographic.html` | Source of the original infographic |
| `canvas/vertical-summary-A3-canvas.pdf` | A3 vertical summary canvas prototype (the slide itself) |
| `canvas/canvas-design.html` | Source of the canvas; print it to PDF at A3 landscape |
| `report/index.html` | Source of the visual report (opens locally in a browser) |
| `research/00-SYNTHESIS.md` | Text summary of everything below |
| `research/01-15-*.md` | Cited deep dives: Monarch, Copilot, Cleo, global players, Australia, Asia-Pacific, market data, user pain points, students and Gen Z, AI-native trends, Malaysia, local player (MAE vs Ryt Bank), everyday money risk in Malaysia, willingness to pay, global framing and revenue ranking |
| `research/12-local-review-tools/` | Scripts that collect and code MAE and Ryt Bank Play reviews (rerunnable) |
| `research/08-user-voice-tools/` | Scripts that collect and code app reviews (rerunnable) |
| `research/BRIEF.md` | The brief every research file followed |
| `Surveys/` | Six interview recordings, kept local only for participant privacy (not in this repo) |

Every number in `research/` cites the URL it came from. Check the file before putting a number on the slide. Numbers marked "(search snippet)" or "(inferred)" need a second look.

## Canvas prototype

**One A3 landscape page.** Monarch Money is the selected startup. Copilot (global), Money Lover (regional) and MAE by Maybank (local) are the related players. The rubric items 1, 2, 2a, 2b and 2c are marked in the left margin. User insights (review complaints, interviews) and our gap sit along the bottom. Every number on it comes from `research/`.

## Infographic version

**[Open the live canvas](https://claude.ai/artifact/FXfcDiwFj2DoS8Dqu8WNoM)**. The same content, redone as an infographic for presenting: bigger text (20 px body, nothing under 14 px), fewer words, a chart or small visual in each cell.

- **Top:** the Malaysia problem (538 e-payments per person a year, 5 places to pay, each app sees only its own) next to Monarch Money as the selected startup.
- **Middle:** Monarch, Copilot, Money Lover and MAE compared row by row, with rubric tags 2a, 2b and 2c on the left.
- **Bottom:** user evidence (2 in 100 still tracking on day 30, review complaints, our 6 interviews) and our gap.

## Updated infographic

`canvas/vertical-summary-A3-infographic-updated.pdf` is the version to submit. Every number on it is checked against `research/`.

- **Problem (top left):** 538 e-payments per Malaysian (BNM, 2025). Digital payers use e-wallets (81%), transfers (70%) and debit cards (56%) (Ipsos, 2026), so each app sees one slice. "Tapping hides the cost. Split apps hide the total.": 31% are likely to spend more online than in a shop, and 26% sometimes or always run short of money (BNM FCI survey 2024). The two are separate findings, never cause and effect. See `research/13-malaysia-everyday-risk.md`.
- **Players:** Monarch Money (selected), Copilot (global category leader, #4 top-grossing US finance app, Dec 2026), Money Lover (regional, built in Hanoi) and MAE by Maybank (local). See `research/15-global-framing-copilot-mae.md` for the "global" framing and a revenue ranking of alternatives.
- **Rows 2a to 2c:** each problem and fix has a short proof chip; each player's users and payers have one evidence line; each key feature has one big number tagged with what it measures (revenue, feature impact, users, app users). MAE's feature is its auto-sorted Expenses tracker; Maybank publishes no tracker-only number, so its value is the share of e-wallet users on the app (Ipsos), tagged as such.
- **User evidence (bottom row):** 42% of Malaysians have started tracking their spending more carefully (UOB, 2025); 1 in 8 bad reviews of 12 mostly US and Australian trackers cite a broken bank link; our 6 interviews; 30 of 41 detailed MAE tracker reviews negative (our count).
- **Our gap:** no app tracks all of a Malaysian's money. Monarch US and Canada only, Copilot US only, Money Lover mostly typed in, MAE Maybank only.
- **Caveats on the sheet:** company figures, estimates, listing claims, our read, our translation and our illustration are labelled.
- **Talk track:** `script/demo-script.md`, for one presenter, about 4:40. It opens with a question, keeps most figures on the poster rather than in speech, and has a cheat sheet for speaking freely.
