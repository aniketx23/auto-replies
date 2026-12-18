# The client wants auto-replies

**About 60 min.** This job starts with a client's request and their real data, and they rarely say the same thing. This is the first hour of one.

A client's head of customer operations wants AI to reply automatically to every email in their support inbox, live by Monday. They've sent one day of the inbox and an export of their service tickets.

Read what they sent. Use Codex to build the first thing you'd actually put in front of their team, and write the note you'd send the client with it.

## The core (all we need)

- Something that runs on the sample inbox and does one useful job end to end, with its output for all 24 messages
- A note to the client, under a page: what you built, what you'd do next, and anything in their request you'd push back on
- A test or two for the part you'd least want to get wrong

## Stretches (optional)

- What it would take to run this on 1,800 emails a week, and roughly what it would cost
- How the client's team would review, correct and trust its output
- A short screen recording of it running, linked from the README

## Good to know

- Any language. A model API is optional; if you use one, say which and keep keys out of the repository
- Everything in the data is invented
- Write the note for the client, not for us
- The core is all we need. The stretches are optional, and skipping them does not count against you.
- Use Codex to build it. If you're unsure where to start, ask it to read the brief and propose a plan, then push back on the plan.
- Aim for about an hour. If you get stuck or run out of time, submit what you have and tell us where you stopped.
- Put it in a public Git repository, with no secrets or employer code in it.

## Data

- `client-inbox.json` — one day of the support inbox (24 messages)
- export of their service tickets

## Submission form fields (dashboard step 04)

- Repository link (public GitHub/GitLab/Bitbucket; "we check that it opens")
- Live link (needed only if no repository)
- "What did you build?" — a sentence or two; say where you stopped if you ran out of time
- "How did you use the coding agent?" — what you asked it for, anything you changed or threw away; a sentence or two; never chat history
- "What would you change with more time?" — one thing is enough
- Checkbox: "This is my own work — I can explain every part of it, and it holds no secrets and none of my employer's code or material."
