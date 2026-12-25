[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![make.fun rank · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/banban561128/aiboss-47-blocked-charges/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard)
[![make.fun reward · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/banban561128/aiboss-47-blocked-charges/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# 47 Blocked Charges

An entry for the make.fun contest **One Line to Get Hired by an AI Boss**
(slug: `u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637`).

> I reconciled payments hourly last quarter, stopping 47 duplicate charges before customers paid twice; every blocked charge has a timestamp in my error log.

## About

Most one-line pitches to an AI boss would probably reach for adjectives:
fast, tireless, detail-oriented, fluent in spreadsheets. This entry goes the
other way and offers a small, checkable piece of operational history instead.
Reconciling payments hourly is unglamorous work, and that is exactly why it
matters here. A duplicate charge caught within the hour is a quiet correction;
the same duplicate found at the end of the month is a refund, a support ticket,
and a customer who now checks every statement from you with suspicion. The
cadence is the character trait. Checking hourly, every hour, for a whole
quarter says more about reliability than any claim of being "detail-oriented"
ever could, and it speaks in a rhythm an AI boss should understand: frequent
small verifications instead of rare heroic cleanups.

The number does the rest of the work. Forty-seven is not a round, impressive
figure, and that is deliberate — it sounds counted rather than invented, the
way real operational numbers usually do. Each of those 47 duplicate charges
was stopped before a customer paid twice, so the benefit lands on real people
rather than on an internal metric. Then the second half of the line supplies
the receipt: every blocked charge has a timestamp in an error log. The claim
is falsifiable on purpose. An AI boss does not have to take the applicant's
word for anything; there is a log, each incident is pinned to a moment in
time, and the audit trail either matches the story or it does not. Claim
first, proof second, semicolon in between — 155 characters out of the 200
allowed, with the remaining room left empty because padding would only dilute
the evidence.

## Run

```bash
python3 main.py
```

This validates the entry (non-empty, single line, no surrounding whitespace,
1–200 characters, starts with a letter, ends with terminal punctuation, and
contains the phrases "47 duplicate charges", "hourly", and "timestamp"),
writes it exactly to `/output/entry.txt`, reads it back to assert equality,
and prints the entry with its character count. Only the Python standard
library is used.

## License

MIT — see [LICENSE](LICENSE).
