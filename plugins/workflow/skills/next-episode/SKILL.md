---
name: next-episode
description: Makes the next short video (reel) in a series for TikTok and Instagram, from script to rendered file, frame check, captions and hand-off. Use when the user asks for the next episode, reel or short, or names a topic or comment request to make one about. Works with the project's own video pipeline, named in CLAUDE.md.
argument-hint: "[topic or comment request]"
---

# Next episode

An **episode** is one short vertical video in a series, posted to TikTok and Instagram. This skill holds the method; the project's own tools do the work. CLAUDE.md should have a `Video pipeline` section naming:

- the **series plan**: where the order of topics lives (a course, a list, a content calendar)
- the **script registry**: the file where each episode's script is written (for example a dict of scripts in a Python file)
- the **voice and timing** command, the **render** command and the **captions** file
- the **hand-off**: how finished videos reach the user's phone (a synced folder, a drive)

When the section is missing, ask the user for these once, then add the section.

## 1. Pick the topic

- With a topic given (`/workflow:next-episode NAME`), make that one. A comment request goes into a **round-up** (step 2) unless the user wants it on its own.
- Otherwise take the first item in the series plan that has no episode yet. List which episodes exist from the registry and the finished videos.
- Anything the video teaches or claims must already be checked by the user, or the expert they trust. Never show a wrong example to contrast with a right one: contrast two right things instead.

Done when you have the topic, its episode number, and every asset it needs (recordings, images, clips).

## 2. Write the script

Add the episode to the registry, following the latest episode's beats. What has worked:

1. **Hook with the answer early.** Show the puzzle ("Can you read this?"), a silent 3-2-1, then the answer by about 4 seconds. Most viewers leave in the first 7–10 seconds, so a payoff saved for the end goes unseen.
2. **Explain in steps**, one idea per beat, with something changing on screen every few seconds (a highlight, a label, a caption).
3. **A close-up beat** for the one thing beginners get wrong, set against something right ("Hear the difference?").
4. **The payoff again**, then the meaning or result.
5. **A call to action that invites a comment**: "Which one next? Tell us in the comments."

Lengths:

- **Single episodes: 30–40 s.**
- **Long formats: 63–70 s.** Challenges ("can you do all 11?"), quizzes, revision reels and round-ups of comment requests run over a minute, the length TikTok's Creator Rewards pays for. Pad with more items or a recap, never with silence.
- **Round-ups:** collect 3–4 requests from the comments and answer them in one long reel, then reply to each asker with it.

Done when the script has its hook, steps, payoff and call to action, and its length fits its format.

## 3. Voice and timing

Run the project's voice and timing command. When it uses a synthetic voice with a speech-to-text check, reword any line it flags (a take with extra or wrong words) and run it again. A line much longer than its words has noise after the speech: trim it. Check that the total length fits step 2.

## 4. Render and check every frame

Run the render command. Then make a contact sheet covering the **whole** video, one frame a second, eight to a row:

```bash
ffmpeg -y -i VIDEO.mp4 -vf "fps=1,scale=216:-1,tile=8xROWS" -frames:v 1 SHEET.png   # ROWS = ceil(seconds / 8)
```

Read the image. Every frame should show the text inside its box, the highlight on the right part, captions and labels in full (not cut off, no missing letters), and the outro at the end. Fix and render again until it does. Renders on the main processor can run two at a time when each writes its own frame folder.

## 5. Captions and hand-off

- Add Instagram and TikTok captions to the captions file: a hook, one or two short lines, a call to action, and a few hashtags. TikTok's comment limit is 150 characters, so keep suggested comment replies under it.
- Hand the video to the user the project's way (for example, sync it to a cloud folder they post from).

## 6. Record and report

- In CLAUDE.md, note the episode: file, length, what it teaches, anything to check by ear. Commit the script and captions (not the video files).
- Tell the user where the video is, its length, what to check by ear, the posting order when episodes refer to each other, and the AI-generated label when the video has a synthetic voice or generated footage.
- Suggested posting rhythm, to test against the account's own numbers: two posts a day, early and late evening for the main audience's time zone, with one long reel a week.
