# First-hour plan: support inbox review queue

**Deliverable:** a deterministic CLI that reads the supplied day of inbox messages and ticket export, then writes a review queue covering every inbox message. Each row preserves a traceable source identifier, shows applicable evidence and rule, and recommends a human action. The CLI never sends email.

## Sequence

1. Inspect the real files: confirm both exports, counts, stable IDs, timestamps, sender/recipient fields, subjects/bodies, threads, ticket links, statuses, and sensitive fields. Do not code around guessed keys.
2. Build a thin input adapter: validate the observed schema, normalize only fields present, retain original IDs, fail clearly on missing required values, define explicit rule order and stable sorting.
3. Run one job end to end: apply conservative rules for proven ticket associations and explicit urgency indicators; place the rest in a reply-review queue. Record rule and evidence for every decision. Export readable and machine-readable results.
4. Verify the 24 rows, reconcile input/output/category counts, and document the command and sample output.

## Tests

- Every input message appears exactly once, retains its ID, and repeated runs are byte-identical.
- Rule precedence is explicit; missing or ambiguous ticket evidence never becomes a confident match.

## Client note direction

Explain that the team can review a complete, auditable first pass with a reason and source evidence for every message. Push back on automatically replying to every email by Monday; agree on escalation and approval rules, then trial supervised drafts on a larger sample. The tool does not send messages.
