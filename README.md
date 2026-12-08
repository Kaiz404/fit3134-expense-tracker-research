# FIT3134: expense-tracking vertical

Competitor and user research for Assessment 1 (vertical summary).

**[Open the visual report](https://claude.ai/artifact/BAR7VYppqteR72gbBXqkLo)**. Start here. It covers the problem, key numbers, slide line-up, positioning map, survey, timing window and opportunities.

## Contents

| Path | What it is |
| --- | --- |
| `canvas/vertical-summary-A3-infographic-updated.pdf` | A3 vertical summary, updated infographic (latest; for Moodle) |
| `canvas/vertical-summary-A3-infographic-updated.html` | Source of the updated infographic; print it to PDF at A3 landscape, no margins |
| `script/demo-script.md` | 5-minute talk track for the updated infographic, with rubric coverage, likely marker questions and a source for every spoken fact |
| `canvas/vertical-summary-A3-infographic.pdf` | A3 vertical summary, original infographic |
| `canvas/vertical-summary-A3-infographic.html` | Source of the original infographic |
| `canvas/vertical-summary-A3-canvas.pdf` | A3 vertical summary canvas prototype (the slide itself) |
| `canvas/canvas-design.html` | Source of the canvas; print it to PDF at A3 landscape |
| `report/index.html` | Source of the visual report (opens locally in a browser) |
| `research/00-SYNTHESIS.md` | Text summary of everything below |
| `research/01-12-*.md` | Cited deep dives: Monarch, Copilot, Cleo, global players, Australia, Asia-Pacific, market data, user pain points, students and Gen Z, AI-native trends, Malaysia, local player (MAE vs Ryt Bank) |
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

`canvas/vertical-summary-A3-infographic-updated.pdf` is the version to submit. Same layout as the infographic above, checked line by line against `research/`.

- **Players:** Monarch Money (selected), Copilot (global), Money Lover (regional) and MAE by Maybank (local). MAE's cells now rest on Maybank's own words and figures: the CEO's 2020 promise to help customers "track their spending", ~8M Tabung savings goals set in MAE (Maybank, Oct 2025), RM7.1M saved through Tabung for Car (Maybank annual report 2025) and 53% of Malaysian e-wallet users on MAE (Ipsos, Apr 2026). Ryt Bank was assessed as the alternate and not used; see `research/12-local-player-mae-vs-ryt.md`.
- **Our review coding:** we searched 20,000 recent MAE Google Play reviews for the expense tracker and read every match by hand. Of the 41 that describe using the expense tracker, 30 are negative, mostly because category edits don't save. This backs Interviewee 6 and our gap.
- **Our gap, player by player:** the bottom-right panel checks each of the 4 players against Malaysia. Monarch is US and Canada only, Copilot is US only (red chips: not in Malaysia), Money Lover is mostly typed in and MAE sees Maybank only (yellow chips: only partly). Sources are in the script's fact table.
- **App logos:** each player's store icon sits beside its name, Monarch's logo is in the selected-startup card, and the five payment places in the top band are logo tiles (cash is a banknote icon).
- **Fewer words, bigger type:** nothing under 12 pt; one big number per 2c cell, each tagged with what it measures (revenue, feature impact, satisfaction, feature use).
- **Caveats on the sheet:** our estimates and inferences, company claims and the illustration in the Copilot cell are labelled as such.
- **Talk track:** `script/demo-script.md`, about 4:48 at a normal pace. It follows the poster's reading order, says each caveat out loud, and lists the research line behind every spoken fact.
