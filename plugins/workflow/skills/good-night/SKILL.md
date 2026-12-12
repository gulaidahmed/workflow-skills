---
name: good-night
description: End-of-day good-night. Runs the checks the day's changes need, records progress, blockers and next steps in the Status section of CLAUDE.md, moves finished history to docs/history.md, saves scratchpad files worth keeping, then commits, pushes and watches CI. Use when the user says good night, is logging off, or is done for the day.
---

# Good night

The next chat starts cold with the `stand-up` skill, built from Status and the project folder alone. Leave both in a state where that stand-up comes out right. The Status layout this skill expects is in the plugin's `templates/status-template.md`.

The user is logging off, so never stop to ask a question during a good-night. Record each open question as the next free board item, with your recommended answer: an unanswered question accepts the recommendation.

## 1. Take stock

- This chat: what got finished, what was decided, what's half-done, which questions are waiting on the user, and what the user said they'd do.
- The repo: uncommitted work, and commits not yet pushed.
- Background jobs still running, such as a long test run.
- **Other chats:** several chats can share one project folder. Changes this chat didn't make, or another session's file in `~/.claude/projects/<project folder>/` changed in the last few minutes, mean another chat may be working, perhaps on its own good-night. Don't race it: wait, or stop and say so. Never edit or commit its files.

Done when you can list every change, decision, open thread and running job from this session.

## 2. Run the checks the changes need

CLAUDE.md lists the project's checks, ideally as a table of "Changed → Run" (for example: any code → the test command; styles → the browser tests; content → regenerate the review sheets). Run every one that applies to today's changes, and every command CLAUDE.md lists under `Good-night`, such as a sync to cloud storage. New outside files (fonts, images, audio) need whatever licence record the project keeps, in the same commit.

Finish every run before step 5. A job still running from earlier either finishes now or goes into Status with its exact command, so the next chat can re-run it.

Done when every applicable check passes, or its failure is fixed or recorded in Status.

## 3. Update Status in CLAUDE.md

- A finished step gets "Done on <date>", plus what was built and where it lives.
- Open threads go under the step they belong to: half-done work, blockers, unanswered questions, offers waiting on the user's go, and jobs for the next chat to start. Each one says what it's waiting on.
- Status is a snapshot: rewrite lines that stopped being true rather than adding new ones.
- Keep Status lean. Move what became history today (how something was built or tested, numbers, settled decisions) into `docs/history.md`, under a `## <date>` section at the top, newest first.
- Write absolute dates, never "today" or "tomorrow".
- **The to-do board** (Eisenhower: Do now, Schedule, Delegate, Drop or park):
  - mark each item the user finished today "Done on <date>", and keep it on the board for a week before moving it to `docs/history.md`
  - add every new thing only the user can do, and every question waiting on them, as the next free ID, with its recommended answer for a question
  - move an item between groups when its urgency changed
- When the user gave feedback on how to work, save it to memory.

Done when a new chat could give the stand-up from Status alone, and every open user task has an ID on the board.

## 4. Save the scratchpad

The scratchpad is temporary and the next chat can't see it. Look through it for anything worth keeping, such as scripts and test drivers. Don't ask during a good-night: leave them in place and name the ones that matter in Status, with their full paths.

## 5. Commit and push

- Commit the Status update with a message starting `Log off <date>:`. The stand-up finds the last good-night by that prefix.
- Commit other finished work that passed step 2. Leave half-done work uncommitted and name it in Status, especially when the main branch deploys to a live site.
- **Stage only the files this chat changed, by name.** Never `git commit -a` or `git add .`: another chat's half-done edits may sit in the same folder. When a shared file such as CLAUDE.md also holds another chat's uncommitted lines, commit a copy built from `git show HEAD:CLAUDE.md` plus your own edits (`git hash-object -w` and `git update-index --cacheinfo`), so their lines stay uncommitted.
- Follow the project's commit-message rules (CLAUDE.md), then push.

Done when nothing finished is left uncommitted and `git status` says the branch is up to date with origin.

## 6. Watch CI

When the project uses GitHub Actions, find the run the push started with `gh run list --branch <main branch> --limit 1`, and follow it in the background until it completes. When it fails, `gh run view <id> --log-failed` names the failing test: fix it, or record it at the top of Status, then commit and push that.

Done when the run is green, or its failure is fixed or recorded.

## 7. Report

A short report from the updated Status, with three headings:

- **Closed today:** what got done, in a few bullets, with board items marked done by ID.
- **Your board:** the open items under Do now, Schedule and Delegate.
- **Next for me:** the agent's next steps, plus the CI result.

Then tell the user it's safe to close the window.
