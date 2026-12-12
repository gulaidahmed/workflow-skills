# What to add to a project's CLAUDE.md

The skills read these sections. Copy them into CLAUDE.md and fill them in; the first `/workflow:good-night` keeps them up to date. Replace `ABC` with a short prefix for the project's to-do items.

```markdown
## Status

Status holds what's true now and what's open. Start a chat with `/workflow:stand-up`; end the day with `/workflow:good-night`, which updates this section, moves finished history to `docs/history.md`, commits, pushes and watches CI.

**Goal:** (the one thing this stretch of work serves, with a number and a date)

**The agent's open to-dos:**
- (what the agent does next, each with what it's waiting on)

**The user's to-do board**, sorted with the Eisenhower matrix. Items are referred to by ID ("ABC-3 done"): mark one done with its date rather than deleting it, and give new items the next free number.
- Do now (urgent, important):
  - ABC-1: ...
- Schedule (important, not urgent):
- Delegate (a quick step from the user, then the agent does the work):
- Drop or park (neither):

### Where things stand

- (one line per part of the project: what's live, what's draft, where it lives)

### How-tos

- **Checks** (the good-night runs each one that applies):

  | Changed | Run |
  | --- | --- |
  | Any code | `npm test` |

- **Stand-up checks:** (anything else the stand-up should look at, such as `curl` on the live site, or files waiting in an upload folder)
- **Good-night:** (commands to run every night, such as a sync to cloud storage)
- **Video pipeline** (for `/workflow:next-episode`): the series plan, the script registry, the voice and timing command, the render command, the captions file, and the hand-off.
- **Analytics** (for the analytics skills): TikTok: @handle; Instagram: @handle; goal: (for example 10,000 TikTok followers).
- **Commits:** (the project's commit-message rules)
```

Also create `docs/history.md`, starting with `# History` and a line saying newest sections come first.
