---
name: stand-up
description: Start-of-chat stand-up. Checks the Status section of CLAUDE.md and the to-do board against the repo, CI, the live site and the project's own checks, then reports blockers, the user's open board and what the agent does next. Use when a new chat opens or the user comes back from a break.
---

# Stand-up

The user is picking up where the last chat left off. They already know what got done, so the stand-up looks forward only. Status in CLAUDE.md is the starting point (the layout this skill expects is in the plugin's `templates/status-template.md`), and the checks below catch anything that changed since it was written. The stand-up is read-only: it leaves the files and git as they are.

## 1. Read

- The `## Status` section of CLAUDE.md, including the user's **to-do board** (items such as `ABC-12`, sorted into Do now, Schedule, Delegate, and Drop or park), the agent's open to-dos, and any `Stand-up checks` the project lists.
- The memory index, if the project has one.
- The last good-night commit: `git log -1 --grep '^Log off' --format='%h %ad %s' --date=short`.

Done when you know every open board item, what Status says is next for the agent, and which questions wait on the user.

## 2. Check

Run these together:

- **Repo:** `git fetch`, then `git status -sb` for uncommitted work and for commits ahead of or behind origin. `git log --oneline <good-night commit>..HEAD` lists commits made since the last good-night.
- **Other chats:** several chats can share one project folder. Uncommitted changes this chat didn't make, or session files in `~/.claude/projects/<project folder>/` changed in the last hour, mean another chat may be working. Say so, and leave its files alone.
- **CI:** `gh run list --branch <main branch> --limit 3`, when the project uses GitHub Actions. When the latest run failed, `gh run view <id> --log-failed` names the failing job and test.
- **Live site:** when Status names one, `curl -s -o /dev/null -w '%{http_code}' <url>` should print `200`.
- **The project's own checks:** run each item under `Stand-up checks` in CLAUDE.md, such as unprocessed recordings, drafts awaiting sign-off, or files waiting in an upload folder.
- **Board:** for each open item, look for signs it's already done (a posted file, a DNS record, a new app version, a merged pull request).

When the repo shows uncommitted work or commits after the good-night commit, the last chat ended without a good-night and Status may be out of date. When the system names the earlier chat's transcript, read its last few exchanges to fill the gap.

Done when every check has a result and each mismatch with Status or the board is noted.

## 3. Start the jobs left for this chat

Status sometimes asks for a job at the start of the next chat, such as a long test run. Start each one in the background now, so it runs while the user reads the stand-up, and report its result when it finishes.

Done when every such job is running, or Status has none.

## 4. Report

No "Done" section: the user knows what they finished. Three headings:

- **Blockers:** only when there are any: a failed CI run, a live site not returning `200`, a stale Status line or board item (one the checks show is done or changed), uncommitted work from a chat that ended without a good-night, or another chat working in the folder.
- **Your board:** the open items under **Do now**, **Schedule** and **Delegate**, each with its ID, one line each, Do now first. Leave out Drop or park unless something there became urgent. Questions waiting on the user sit here too, each with its recommended answer; a question not yet on the board gets the next free ID in the report, and the next good-night adds it to the board.
- **Next for me:** the agent's own next steps from Status, with the jobs from step 3 marked as running.

Done when the report covers every check from step 2, every open board item and every open thread in Status.
