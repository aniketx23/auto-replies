# Kelvin support inbox review queue

A Python standard library CLI reads the supplied one-day inbox and service-ticket snapshot, then creates an auditable, human-review queue. It processes all 24 messages. It never sends email or changes tickets.

## Run

From the repository root:

```sh
python3 -m src.auto_replies
```

This reads `data/client-inbox.json` and writes `output/review-queue.json` and `output/review-queue.md`. Override paths with `--input`, `--json-output`, and `--md-output`.

## Test

```sh
python3 -m unittest tests/test_auto_replies.py
```

## Design

- Messages are sorted by received timestamp and ID. Each retains its source ID, a reason, and source evidence. No full bodies or sensitive identifiers are copied into the output.
- A ticket matches only if the message contains exactly one complete five-digit `SR` reference and that normalized reference exactly exists in the export. Spaces and case are normalized. `SR-4011` and absent `SR-40160` are not matched.
- Safety, privacy, complaints, refunds, and technician arrival concerns take precedence over service-status drafts. Cancellation and other requests needing a system change stay with a human.
- Drafts are generated only for exact ticket matches with a future scheduled visit and date/slot, or a known `awaiting_part` status. Each draft states the 07:00 export time and avoids promising a technician arrival or a live confirmation. Every draft requires approval.
- Refund requests escalate because this export contains no order, return, or refund evidence. Ticket status does not establish those facts.

## Sample output

The committed output covers 24 messages: **7 drafts for review, 11 escalations, 4 other human reviews, 1 accounts route, and 1 business route**. See [review-queue.md](output/review-queue.md) for the readable queue and [review-queue.json](output/review-queue.json) for structured rows.

## Live demo
Public demo: https://aniketx23.github.io/auto-replies/

Preview the read-only browser page from the repository root:

```sh
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173/`. It loads the committed review queue, shows all 24 decisions, and exposes only privacy-safe fields. It has no backend, API key, email integration, or send control.

## Limits and next step

This is a one-day, read-only sample from an export captured before the emails. It cannot see subsequent ticket changes, confirm a technician's location, inspect attachments, validate identity, verify order/refund facts, cancel service, or make a new booking. Category detection uses explicit phrases; language variants and unseen patterns need human review and more sample data. Before any live deployment, connect approved source systems, add a reviewer correction workflow, and measure false matches and escalations on a larger labeled sample. There is no model, API, email integration, or automatic sending.
