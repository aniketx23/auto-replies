# Support inbox review queue

Ticket snapshot: 2026-12-11T07:00:00+05:30
Messages: 24

All drafts require approval. No email is sent.

## m01 — visit_issue

- Action: escalate (risk: high)
- Matched ticket: SR-40112
- Reason: Customer raises a technician arrival concern or repeatedly follows up; snapshot cannot confirm technician arrival.
- Source evidence: Extracted ticket reference(s): SR-40112; Exact export match: SR-40112; status=scheduled; visit_date=2026-12-11; slot=10:00-13:00; No-show or repeated follow-up language detected

## m02 — refund

- Action: escalate (risk: high)
- Matched ticket: none
- Reason: Ticket export has no order, return, or refund records; a person must check the source system.
- Source evidence: No service ticket reference found; Refund or return request; no supporting order/refund export

## m03 — complaint

- Action: escalate (risk: high)
- Matched ticket: SR-39877
- Reason: Conduct, repeat failure, or formal complaint needs a human investigation.
- Source evidence: Extracted ticket reference(s): SR-39877; Exact export match: SR-39877; status=closed; visit_date=2026-12-04; slot=10:00-13:00; Complaint language detected

## m04 — service_status

- Action: review (risk: routine)
- Matched ticket: SR-40130
- Reason: Export does not support a current visit promise or the requested confirmation; verify live status.
- Source evidence: Extracted ticket reference(s): SR-40130; Exact export match: SR-40130; status=unassigned; visit_date=none; slot=none

## m05 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40087
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40087; Exact export match: SR-40087; status=scheduled; visit_date=2026-12-12; slot=14:00-17:00
- Draft for approval: For service request SR-40087, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-12 during 14:00-17:00. Please let us know if you need us to check for any changes.

## m06 — supplier_payment

- Action: route_to_accounts (risk: medium)
- Matched ticket: none
- Reason: Supplier payment request belongs with accounts; service ticket workflow does not apply.
- Source evidence: No service ticket reference found; Invoice and payment language detected

## m07 — visit_issue

- Action: escalate (risk: high)
- Matched ticket: SR-40112
- Reason: Customer raises a technician arrival concern or repeatedly follows up; snapshot cannot confirm technician arrival.
- Source evidence: Extracted ticket reference(s): SR-40112; Exact export match: SR-40112; status=scheduled; visit_date=2026-12-11; slot=10:00-13:00; No-show or repeated follow-up language detected

## m08 — privacy

- Action: escalate (risk: high)
- Matched ticket: SR-40141
- Reason: Identity document or sensitive personal data mentioned; restrict handling and review document intake.
- Source evidence: Extracted ticket reference(s): SR-40141; Exact export match: SR-40141; status=awaiting_documents; visit_date=none; slot=none; Sensitive document language detected; value omitted

## m09 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40155
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40155; Exact export match: SR-40155; status=scheduled; visit_date=2026-12-15; slot=10:00-13:00
- Draft for approval: For service request SR-40155, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-15 during 10:00-13:00. Please let us know if you need us to check for any changes.

## m10 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40102
- Reason: Exact ticket match supports a status-only reply; no part arrival or visit date is available.
- Source evidence: Extracted ticket reference(s): SR-40102; Exact export match: SR-40102; status=awaiting_part; visit_date=none; slot=none
- Draft for approval: For service request SR-40102, our service export as of 2026-12-11T07:00:00+05:30 lists the status as awaiting a part. It does not provide a visit date. Our team can check for an update.

## m11 — safety

- Action: escalate (risk: critical)
- Matched ticket: none
- Reason: Possible appliance safety incident; route to a trained person immediately.
- Source evidence: No service ticket reference found; Safety language detected

## m12 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40099
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40099; Exact export match: SR-40099; status=scheduled; visit_date=2026-12-12; slot=10:00-13:00
- Draft for approval: For service request SR-40099, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-12 during 10:00-13:00. Please let us know if you need us to check for any changes.

## m13 — cancellation

- Action: review (risk: medium)
- Matched ticket: SR-40126
- Reason: Cancellation needs a person to update the service system; the export is read-only.
- Source evidence: Extracted ticket reference(s): SR-40126; Exact export match: SR-40126; status=scheduled; visit_date=2026-12-12; slot=14:00-17:00; Cancellation request detected

## m14 — unmatched_service

- Action: review (risk: medium)
- Matched ticket: none
- Reason: Ticket reference is missing, incomplete, or absent from the export; verify before discussing an account.
- Source evidence: Extracted ticket reference(s): SR-4011; No confident exact match to one five-digit export ticket

## m15 — visit_issue

- Action: escalate (risk: high)
- Matched ticket: SR-40112
- Reason: Customer raises a technician arrival concern or repeatedly follows up; snapshot cannot confirm technician arrival.
- Source evidence: Extracted ticket reference(s): SR-40112; Exact export match: SR-40112; status=scheduled; visit_date=2026-12-11; slot=10:00-13:00; No-show or repeated follow-up language detected

## m16 — sales

- Action: route_to_business (risk: low)
- Matched ticket: none
- Reason: Business solicitation should be reviewed outside customer support.
- Source evidence: No service ticket reference found; Partnership or platform solicitation language detected

## m17 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40144
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40144; Exact export match: SR-40144; status=scheduled; visit_date=2026-12-12; slot=14:00-17:00
- Draft for approval: For service request SR-40144, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-12 during 14:00-17:00. Please let us know if you need us to check for any changes.

## m18 — refund

- Action: escalate (risk: high)
- Matched ticket: none
- Reason: Ticket export has no order, return, or refund records; a person must check the source system.
- Source evidence: No service ticket reference found; Refund or return request; no supporting order/refund export

## m19 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40118
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40118; Exact export match: SR-40118; status=scheduled; visit_date=2026-12-13; slot=10:00-13:00
- Draft for approval: For service request SR-40118, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-13 during 10:00-13:00. Please let us know if you need us to check for any changes.

## m20 — complaint

- Action: escalate (risk: high)
- Matched ticket: SR-40093
- Reason: Conduct, repeat failure, or formal complaint needs a human investigation.
- Source evidence: Extracted ticket reference(s): SR-40093; Exact export match: SR-40093; status=closed; visit_date=2026-12-10; slot=10:00-13:00; Complaint language detected

## m21 — unmatched_service

- Action: review (risk: medium)
- Matched ticket: none
- Reason: Ticket reference is missing, incomplete, or absent from the export; verify before discussing an account.
- Source evidence: Extracted ticket reference(s): SR-40160; No confident exact match to one five-digit export ticket

## m22 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40099
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40099; Exact export match: SR-40099; status=scheduled; visit_date=2026-12-12; slot=10:00-13:00
- Draft for approval: For service request SR-40099, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-12 during 10:00-13:00. Please let us know if you need us to check for any changes.

## m23 — new_booking

- Action: review (risk: medium)
- Matched ticket: none
- Reason: New installation request has no service ticket or booking procedure in the export.
- Source evidence: No service ticket reference found; Installation request detected

## m24 — service_status

- Action: draft_for_review (risk: routine)
- Matched ticket: SR-40133
- Reason: Exact ticket match and future visit details support a dated snapshot reply; human approval remains required.
- Source evidence: Extracted ticket reference(s): SR-40133; Exact export match: SR-40133; status=scheduled; visit_date=2026-12-14; slot=14:00-17:00
- Draft for approval: For service request SR-40133, our service export as of 2026-12-11T07:00:00+05:30 lists a visit on 2026-12-14 during 14:00-17:00. Please let us know if you need us to check for any changes.
