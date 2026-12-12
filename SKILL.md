---
name: gbp-daily-optimizer
description: Daily Google Business Profile optimisation for a local business (default - AI & Digital Marketing Agency by Suraj Nagarwal, Rohini, Delhi). Use when asked to run the daily GBP routine, post to the Google profile, reply to reviews, check Maps rankings, or optimise a client's Google Business Profile.
---

# Google Business Profile daily optimiser

Runs one safe, daily optimisation pass on a Google Business Profile through the
built-in browser, signed in to a Google account that is a Manager on the profile.
Business details live in `config/business.json`; for a client, copy that file and
change the values.

## Before anything: load the config and the log

1. Read `config/business.json` (name, address, categories, services, areas, keywords, website, booking link).
2. Read `logs/activity-log.md`. Never repeat a post topic used in the last 14 days.
3. Open `https://business.google.com/locations` in the built-in browser. If the profile is not listed,
   stop and report: "Manager access missing for <account>".

## Daily tasks (every run)

1. **Check status.** Open the profile's Edit profile panel. Record any field marked
   "Not approved", "Pending" or any suspension / verification notice. If the profile is
   suspended or asks for re-verification, STOP all edits and report it.
2. **Reply to new reviews.** Open Read reviews. For every review without an owner reply,
   write a short, personal reply (2-3 sentences): thank them by first name, mention the
   service they named, mention the area naturally once. Never offer anything in return,
   never argue. For a review of 3 stars or less, draft the reply and report it instead of posting.
3. **Publish one Google post** (Update type), 150-300 words, rotating these themes by weekday:
   - Mon: local SEO / Google profile tip for Delhi businesses
   - Tue: a service spotlight from `services` in the config
   - Wed: a client result (only real results listed in `config/results.md`; skip the theme if empty)
   - Thu: Instagram / Facebook marketing tip
   - Fri: offer - free local visibility audit
   - Sat: Meta ads tip for local businesses
   - Sun: behind the scenes / founder note
   Use one primary keyword from `keywords` and one locality from `areas` in each post.
   No phone numbers or URLs in the text (Google rejects them), no ALL CAPS, no fake claims or invented numbers.
   End with "Tap the button to message us on WhatsApp." and add a "Learn more" button linking to the
   `whatsapp` value in the config (use "Call now" only if it appears, i.e. the phone is approved).
4. **Answer Q&A** if new questions exist, using only facts from the config.
5. **Log** the run in `logs/activity-log.md`: date, post topic, reviews replied, issues found.

## Weekly tasks (run on Mondays as well as the daily tasks)

- **Rank check.** Search Google Maps for each phrase in `rank_keywords` and record the profile's
  position in the first 20 results (or "not in top 20") in `logs/rankings.csv`.
- **Competitor check.** Note the review count of the top 3 results for the main keyword.
- **Photo reminder.** If fewer than 4 photos were added in the last 30 days, report it
  (photos must be real; do not upload stock or AI images as business photos).

## Monthly tasks (1st of the month)

- Review services and descriptions against the keywords; update at most 2 service descriptions.
- Build a short report (performance: calls, website clicks, direction requests; rankings trend;
  reviews gained) and save it to `reports/YYYY-MM.md`.

## Hard rules (protect the profile from suspension)

- Never change the business name, address, primary category or phone without the owner's explicit OK.
- Never resubmit a field Google marked "Not approved" more than once a week; report it instead.
- At most ONE profile-info edit per day (description, category, service). Posts and replies don't count.
- Never write, buy, swap or incentivise reviews. Review requests go only to real customers.
- Never keyword-stuff the name, posts or replies.
- Stop and report if Google shows any policy warning.
- Do NOT change the owner's social media (Facebook, Instagram, LinkedIn, YouTube) until the owner says the
  Google Business Profile has started bringing paying clients. Reading them is fine; editing is not.

## Output of each run

A 5-line summary: post published (topic), reviews replied, pending/rejected fields, ranking changes
(weekly), and anything the owner must do.
