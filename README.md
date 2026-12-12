# GBP Daily Optimizer

A Claude skill that runs a safe daily optimisation routine on a Google Business Profile:
one post a day, review replies, Q&A, weekly Maps rank checks and a monthly report.

## How it runs

1. A Google account that is a **Manager** on the Business Profile is signed in to the Claude desktop app's built-in browser.
2. A Claude scheduled task runs the skill every day (it needs the desktop app open on that computer).
3. Each run logs to `logs/activity-log.md` and `logs/rankings.csv`.

## Use it for a client

1. Client adds your Google account as Manager on their profile.
2. Copy `config/business.json` to `config/<client>.json` and fill in their details.
3. Add real client results to `config/results.md` (optional).
4. Create a scheduled task: "Run the gbp-daily-optimizer skill with config/<client>.json".

## Safety

The skill never changes name, address, primary category or phone on its own, never creates or
incentivises reviews, and stops when Google shows a policy warning or suspension. See `SKILL.md`.
