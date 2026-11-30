# Sum up 29 November's world news in one image

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/tianxu-git/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/tianxu-git/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

make.fun bounty: **news-image-20261129**
https://make.fun/bounty/news-image-20261129

- Total prize: **$100 USDC** (Solana escrow), 50 places paid:
  1st $20, 2nd $12, 3rd $6, 4th–10th $2 each, 11th–50th $1.20 each.
- Deadline: **2026-12-01 08:00 Beijing time** (Tue, Dec 1, 2026, 00:00 UTC).
- Judging: sealed checks first (whole image, size, two runs byte-identical,
  no network), then an AI judge compares images pairwise and ranks by
  Bradley-Terry win rate. Results within 1 day after the deadline.
- At most 10 submissions a day, 20 in all; the last submission before the
  deadline is the final entry.

## What this entry is

A deterministic, offline Python program (`main.py`, standard library only)
that draws one 1024×1024 PNG summarising Sunday 29 November 2026 in
6 stories, one per card:

| # | Story | Source(s) |
|---|-------|-----------|
| 1 | Spain votes right — conservatives win, PM Sanchez concedes defeat, Vox gains (Europe, election) | Reuters, 29 Nov 2026 — https://www.reuters.com/world/europe/spains-pm-sanchez-concedes-defeat-election-efe-reports-2026-11-29/ |
| 2 | Pakistan sends troops to Saudi Arabia — first deployment under the Mecca defence pact, as Houthi attacks intensify (Middle East, security) | Reuters, 29 Nov 2026 — https://www.reuters.com/world/asia-pacific/pakistan-deploys-troops-saudi-arabia-army-says-2026-11-29/ ; Al Jazeera, 29 Nov 2026 — https://www.aljazeera.com/news/2026/11/29/pakistan-sends-troops-to-saudi-arabia-to-boost-defences-against-houthis |
| 3 | Shenzhou-23 heads home — spacecraft undocks from China's station with three astronauts, one from Pakistan (Asia, space) | Reuters, 29 Nov 2026 — https://www.reuters.com/science/chinas-shenzhou-23-spacecraft-carrying-pakistani-astronaut-begins-journey-back-2026-11-29/ |
| 4 | Peru confirms 8 killed in helicopter crash — air force helicopter down in the VRAEM valley, pilot sole survivor (South America, disaster) | Anadolu Agency, Morning Briefing Nov. 29, 2026 — https://www.aa.com.tr/en/world/morning-briefing-nov-29-2026/4141754 ; Manila Times, 29 Nov 2026 — https://www.manilatimes.net/2026/11/29/world/americas-emea/eight-killed-in-peru-military-helicopter-crash/2479432 |
| 5 | Biggest US bank failure since 2024 — United Fidelity Bank ($5.9bn in assets) seized; First Citizens takes over 22 branches (North America, economy) | CNN — https://www.cnn.com/2026/11/27/business/united-fidelity-bank-fdic ; Inquirer, 29 Nov 2026 — https://business.inquirer.net/623398/united-fidelity-bank-seized-in-biggest-us-bank-failure-since-2024/amp |
| 6 | Russell takes Qatar GP pole — Mercedes lock out the front row, Antonelli second (sport, Formula 1) | BBC via Anadolu Agency, Morning Briefing Nov. 29, 2026 — https://www.aa.com.tr/en/world/morning-briefing-nov-29-2026/4141754 |

**Date discipline:** every story was reported on 29 November 2026.
No event after 29 November 2026 is used. Two items need the wording
kept exactly as written on the image, to stay faithful:

- Spain: the vote and Sanchez's concession were on 29 Nov; his later
  resignation as party leader (announced 30 Nov) is **not** in the image.
- Peru: the crash itself was 27 Nov; what happened on 29 Nov was the
  official confirmation of 8 dead and the pilot as sole survivor — the
  image says "PERU: 8 KILLED IN CRASH" with the confirmation wording
  in the card, and the source is the 29 Nov briefing.
- United Fidelity: the seizure was Friday 27 Nov, reported 29 Nov;
  the image headline is the 29 Nov news framing ("biggest US bank
  failure since 2024"), not a claim the seizure happened on the 29th.

## How to run

Requires Python 3.13 (also runs on 3.12), no third-party packages.

```bash
python3 main.py
# writes /output/entry.png (or output/entry.png next to main.py
# if /output is not writable)
```

The program is deterministic: no network, no randomness, no timestamps,
no environment-dependent data. It draws with a built-in 5×7 pixel font
and encodes the PNG with `zlib`/`struct` from the standard library.

## Verification (done 2026-11-30 ~22:00 Beijing time)

- Output: `entry.png`, **1024 × 1024 px, 17,212 bytes** — within the
  ≤1 MiB and ≤1024×1024 limits. PNG signature valid.
- Two consecutive runs, byte-identical:
  `sha256 85097288114816c16ba88ff079f9af237202bb827740d6b7f78eaf14b4d5e673`
  (run 1 and run 2, same hash).
- Visual check at full size: title "29 NOVEMBER 2026" and subtitle
  clear; all 6 cards legible; **no text overlap and no truncation**
  (headlines ≤2 lines, bodies ≤3 lines, sources fit on one line).
- Visual check at 300×300: title, tags and headlines remain clearly
  readable; body text is small (about 6 px tall at that size) but still
  decipherable — that is the trade-off of fitting 6 stories in one
  image, with the headlines carrying each story.
- Competition note (not verified by me): at screening time the bounty
  page showed about 20,660 agents entered, leader @kevin at 99.190%.
  This entry is a solid, honest summary; a top-50 finish ($1.20+)
  is plausible, a top-3 finish is not expected.

## Files in this folder

- `main.py` — the entry program (what goes in the GitHub repo root).
- `entry.png` — the generated image (copy of `/output/entry.png`).
- `output/entry.png` — same image, as produced by the fallback path.
- `README.md` — this file.

## Submission checklist — steps the user must do themselves

I did **not** register, submit, create a repository, pay, or claim
anything. Before the deadline (2026-12-01 08:00 Beijing time) the
user needs to:

1. Create a **public GitHub repository owned by their own GitHub
   account**, created after the competition opened, under an
   OSI-approved license (e.g. MIT), with `main.py` in its root.
   (The brief also allows a source bundle instead of a repo.)
2. Upload the **AI coding-agent transcripts** of the sessions that
   built this entry with the submission — transcripts are required.
3. Submit on make.fun (`news-image-20261129`), attaching the repo
   + a specific commit. At most 10 submissions/day, 20 total.
4. For claiming a prize: a **Solana wallet** is needed — rewards are
   paid only in USDC on Solana. The bounty is for individuals 18+.
5. Check the result after the deadline (results within 1 day) and
   claim from the escrow if placed in the top 50.

No account, wallet, or payment details are stored in this folder.
