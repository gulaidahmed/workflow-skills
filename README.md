# Workflow skills for Claude Code

Five skills for running a project day to day with Claude Code:

| Skill | What it does |
|---|---|
| `/workflow:stand-up` | Start of a chat: checks Status in CLAUDE.md against the repo, CI and the live site, then reports blockers, your to-do board and the agent's next steps |
| `/workflow:good-night` | End of the day: runs the checks, updates Status and the board, moves history to `docs/history.md`, commits, pushes and watches CI |
| `/workflow:next-episode` | Makes the next short video in a series for TikTok and Instagram with your project's own video tools, and checks every frame |
| `/workflow:daily-analytics-capture` | Records TikTok and Instagram numbers in `analytics/*.csv` through Claude in Chrome, read-only |
| `/workflow:weekly-analytics-review` | Writes the week's review from those tables, with what stands out and a decision for you |

## Install

You need access to this private repo, and git on your computer signed in to GitHub (`gh auth login`, then `gh auth setup-git`). Then, in Claude Code:

```
/plugin marketplace add gulaidahmed/workflow-skills
/plugin install workflow@workflow-skills
```

Updates: `/plugin marketplace update workflow-skills`.

## Set up a project

The skills run from a `## Status` section in the project's CLAUDE.md. Copy the sections in `plugins/workflow/templates/status-template.md` into it and fill them in: the goal, the to-do board, the checks, and the video and analytics details if you use those skills. The first good-night keeps them up to date.

## Scheduled analytics

In the Claude desktop app, add two scheduled tasks in the project:

- **Daily**, prompt `/workflow:daily-analytics-capture`, at a time you're usually at the computer. Chrome may ask you to allow TikTok and Instagram each run.
- **Weekly**, prompt `/workflow:weekly-analytics-review`, a few hours after that day's capture.

Press **Run now** on each once and choose **Always allow** for each command it asks about, so later runs don't stop at a prompt.

## Notes

- `record.py` (in `skills/daily-analytics-capture/`) needs only Python 3 and writes plain CSV files.
- The analytics skills only read: they never post, like, comment or change a setting.
- Lessons built in: stage only your own files when several chats share a folder; read the answer early in short videos (most viewers leave within 10 seconds); keep long formats over a minute for TikTok's Creator Rewards.
