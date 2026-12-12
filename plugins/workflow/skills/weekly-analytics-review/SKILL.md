---
name: weekly-analytics-review
description: Writes the week's analytics review from the CSV tables the daily capture keeps: followers against a week ago, each post's views gained, watch time, what stands out, and a decision for the user. Use when the user asks for the weekly review, or from a weekly scheduled task.
---

# Weekly analytics review

Turns the week's captures into one page the user reads before choosing one change for next week. It uses `record.py` from the `daily-analytics-capture` skill (in the plugin's `skills/daily-analytics-capture/` folder, next to this skill's folder). Work in the project folder.

## Set-up, once

A weekly scheduled task in the Claude desktop app with the prompt `/workflow:weekly-analytics-review`, a few hours after the daily capture's run on the same day. Run it once with **Run now** and choose **Always allow** for its commands.

## Steps

1. **Check the data is fresh:** the last rows of `analytics/account-stats.csv` should be from the last day or so. If not, say so at the top of the report, and still write the review from what is there.
2. Run `python3 <plugin>/skills/daily-analytics-capture/record.py review`. It writes `analytics/reviews/YYYY-MM-DD.md`.
3. Read the review and the tables. Replace the placeholder under **What stands out** with at most 4 short bullets drawn only from the numbers, for example:
   - the post that gained the most views, and the weakest, and what differs between them (topic, hook, length, posting time)
   - how average watch time and the share watched to the end are moving, and how long viewers stay compared with the videos' length
   - follower growth against the goal in CLAUDE.md
   - whether posting time shows anything yet (say plainly when there are too few posts to tell)
   Plain English, no jargon. Leave **Decision for next week** for the user, but offer two options under it, one marked recommended.
4. Give the user the review: send the file if a file-sending tool is available, or show it in the reply, with a one-line summary (followers and the week's change).

## Rules

- Never change a number in the tables by hand.
- Say when a pattern rests on too few posts to trust.
- Don't commit or push; the good-night commits the review.
