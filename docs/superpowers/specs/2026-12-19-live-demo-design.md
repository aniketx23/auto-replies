# Live review-queue demo

## Purpose

Give ID8NXT a public page where reviewers can see the take-home output working, without adding a backend, credentials, or email-sending behavior.

## Scope

The page will load the committed `output/review-queue.json` file and show:

- the 24-message total;
- action counts (draft for review, escalate, review, and routed messages);
- one compact row per message with ID, category, risk, action, matched ticket, and reason;
- a clear statement that drafts require human approval and no email is sent.

It will not show raw message bodies, phone numbers, identity numbers, or full ticket data. It will not accept customer input, call an API, send email, or mutate tickets.

## Architecture

A static `index.html` plus a small browser script and stylesheet. The page fetches the same committed JSON artifact produced by `python3 -m src.auto_replies`. Relative paths keep local preview and Vercel deployment identical. No package dependency or build step is required.

## Interaction and accessibility

Use native controls only: a filter select and a text search field. Render rows as semantic sections/table content with visible labels, keyboard-focusable controls, readable contrast, responsive layout, and a no-results state. Keep the visual treatment restrained and client-facing rather than marketing-oriented.

## Verification

Run the CLI first, serve the repository as a static site, and verify in a real browser that the summary shows 24 messages, the counts match the JSON, filtering works, and no sensitive raw body data appears. Then deploy the same static files and repeat the checks at the public URL.
