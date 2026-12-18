"""Build an auditable, offline review queue from the supplied inbox export."""
from __future__ import annotations

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TICKET_REF = re.compile(r"(?<![A-Za-z0-9_])SR[\s-]*(\d{4,6})(?![A-Za-z0-9_])", re.I)
SENSITIVE = re.compile(r"\baadhaar\b|\bidentity document\b|\bpersonal data\b", re.I)
SAFETY = re.compile(r"\bburning\b|\bsmell of burning\b|\bfire\b|\bsmoke\b|\bshock\b|\belectrical\b|\bis it safe\b", re.I)
COMPLAINT = re.compile(r"\bconsumer forum\b|\brude\b|\bextra in cash\b|\bwrong technician behaviour\b|\bthird visit\b", re.I)
REFUND = re.compile(r"\brefund\b|\breturned\b|\bmoney back\b", re.I)
CANCEL = re.compile(r"\bcancel\b", re.I)
NO_SHOW = re.compile(r"\bnobody\b|\bstill nobody\b|\bthird mail\b|\bday off\b", re.I)
ARRIVAL_CONCERN = re.compile(
    r"\btechnician\b.*\b(kab|when|where|visit|confirm|come|arriv|today|tomorrow)\b"
    r"|\b(kab|when|where)\b.*\btechnician\b"
    r"|\btechnician visit\b"
    r"|\bvisit\b.*\b(confirm|tomorrow|today)\b",
    re.I,
)


def read_input(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("inbox"), list):
        raise ValueError("Expected an object with an inbox list")
    export = data.get("open_tickets_export")
    if not isinstance(export, dict) or not isinstance(export.get("tickets"), list) or not isinstance(export.get("exported_at"), str):
        raise ValueError("Expected open_tickets_export with tickets and exported_at")
    ids = set()
    for message in data["inbox"]:
        if not isinstance(message, dict) or any(not isinstance(message.get(key), str) for key in ("id", "received", "subject", "body")):
            raise ValueError("Every message needs string id, received, subject, and body")
        if message["id"] in ids:
            raise ValueError("Duplicate message id")
        ids.add(message["id"])
        datetime.fromisoformat(message["received"])
    datetime.fromisoformat(export["exported_at"])
    ticket_ids = set()
    for ticket in export["tickets"]:
        if not isinstance(ticket, dict) or any(key not in ticket for key in ("ticket", "product", "status", "visit_date", "slot")):
            raise ValueError("Incomplete ticket row")
        ticket_id = ticket["ticket"]
        if not isinstance(ticket_id, str) or not re.fullmatch(r"SR-\d{5}", ticket_id) or ticket_id in ticket_ids:
            raise ValueError("Invalid or duplicate export ticket")
        ticket_ids.add(ticket_id)
    return data


def references(text: str) -> list[str]:
    return sorted({"SR-" + match.group(1) for match in TICKET_REF.finditer(text)})


def timestamp_key(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def classify(message: dict[str, str], tickets: dict[str, dict[str, Any]], exported_at: str) -> dict[str, Any]:
    text = message["subject"] + "\n" + message["body"]
    refs = references(text)
    known = [ref for ref in refs if ref in tickets]
    # Any incomplete, unknown, or conflicting reference blocks a confident association.
    matched = known[0] if len(refs) == 1 and len(known) == 1 and re.fullmatch(r"SR-\d{5}", refs[0]) else None
    ticket = tickets.get(matched) if matched else None
    evidence: list[str] = []
    if refs:
        evidence.append("Extracted ticket reference(s): " + ", ".join(refs))
    else:
        evidence.append("No service ticket reference found")
    if ticket:
        evidence.append(f"Exact export match: {matched}; status={ticket['status']}; visit_date={ticket['visit_date'] or 'none'}; slot={ticket['slot'] or 'none'}")
    elif refs:
        evidence.append("No confident exact match to one five-digit export ticket")

    category = "service_status"
    risk = "routine"
    action = "review"
    reason = "Service status request requires human review."
    draft = None
    if SAFETY.search(text):
        category, risk, action = "safety", "critical", "escalate"
        reason = "Possible appliance safety incident; route to a trained person immediately."
        evidence.append("Safety language detected")
    elif SENSITIVE.search(text):
        category, risk, action = "privacy", "high", "escalate"
        reason = "Identity document or sensitive personal data mentioned; restrict handling and review document intake."
        evidence.append("Sensitive document language detected; value omitted")
    elif COMPLAINT.search(text):
        category, risk, action = "complaint", "high", "escalate"
        reason = "Conduct, repeat failure, or formal complaint needs a human investigation."
        evidence.append("Complaint language detected")
    elif REFUND.search(text):
        category, risk, action = "refund", "high", "escalate"
        reason = "Ticket export has no order, return, or refund records; a person must check the source system."
        evidence.append("Refund or return request; no supporting order/refund export")
    elif ARRIVAL_CONCERN.search(text) or NO_SHOW.search(text):
        category, risk, action = "visit_issue", "high", "escalate"
        reason = "Customer raises a technician arrival concern or repeatedly follows up; snapshot cannot confirm technician arrival."
        evidence.append("Technician arrival or repeated follow-up language detected")
    elif CANCEL.search(text):
        category, risk, action = "cancellation", "medium", "review"
        reason = "Cancellation needs a person to update the service system; the export is read-only."
        evidence.append("Cancellation request detected")
    elif "invoice" in text.lower() and "payment" in text.lower():
        category, risk, action = "supplier_payment", "medium", "route_to_accounts"
        reason = "Supplier payment request belongs with accounts; service ticket workflow does not apply."
        evidence.append("Invoice and payment language detected")
    elif "partnership" in text.lower() or "platform" in text.lower():
        category, risk, action = "sales", "low", "route_to_business"
        reason = "Business solicitation should be reviewed outside customer support."
        evidence.append("Partnership or platform solicitation language detected")
    elif "installation" in text.lower() and not refs:
        category, risk, action = "new_booking", "medium", "review"
        reason = "New installation request has no service ticket or booking procedure in the export."
        evidence.append("Installation request detected")
    elif not matched:
        category, risk, action = "unmatched_service", "medium", "review"
        reason = "Ticket reference is missing, incomplete, or absent from the export; verify before discussing an account."
    elif ticket:
        status = ticket["status"]
        received_date = datetime.fromisoformat(message["received"]).date().isoformat()
        if status == "scheduled" and ticket["visit_date"] and ticket["slot"] and ticket["visit_date"] > received_date:
            action = "draft_for_review"
            reason = "Exact ticket match and future visit details support a dated snapshot reply; human approval remains required."
            draft = (f"For service request {matched}, our service export as of {exported_at} lists a visit on "
                     f"{ticket['visit_date']} during {ticket['slot']}. Please let us know if you need us to check for any changes.")
        elif status == "awaiting_part":
            action = "draft_for_review"
            reason = "Exact ticket match supports a status-only reply; no part arrival or visit date is available."
            draft = (f"For service request {matched}, our service export as of {exported_at} lists the status as awaiting a part. "
                     "It does not provide a visit date. Our team can check for an update.")
        else:
            reason = "Export does not support a current visit promise or the requested confirmation; verify live status."
    return {"message_id": message["id"], "received": message["received"], "ticket_references": refs,
            "matched_ticket": matched, "category": category, "risk": risk, "action": action,
            "reason": reason, "source_evidence": evidence, "reply_draft": draft}


def build_queue(data: dict[str, Any]) -> dict[str, Any]:
    export = data["open_tickets_export"]
    tickets = {row["ticket"]: row for row in export["tickets"]}
    rows = [classify(message, tickets, export["exported_at"]) for message in data["inbox"]]
    rows.sort(key=lambda row: (timestamp_key(row["received"]), row["message_id"]))
    counts = {key: sum(row["action"] == key for row in rows) for key in sorted({row["action"] for row in rows})}
    return {"exported_at": export["exported_at"], "message_count": len(rows), "action_counts": counts, "rows": rows}


def render_markdown(queue: dict[str, Any]) -> str:
    lines = ["# Support inbox review queue", "", f"Ticket snapshot: {queue['exported_at']}",
             f"Messages: {queue['message_count']}", "", "All drafts require approval. No email is sent.", ""]
    for row in queue["rows"]:
        lines.extend([f"## {row['message_id']} — {row['category']}", "",
                      f"- Action: {row['action']} (risk: {row['risk']})",
                      f"- Matched ticket: {row['matched_ticket'] or 'none'}",
                      f"- Reason: {row['reason']}",
                      "- Source evidence: " + "; ".join(row["source_evidence"])])
        if row["reply_draft"]:
            lines.append("- Draft for approval: " + row["reply_draft"])
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/client-inbox.json"))
    parser.add_argument("--json-output", type=Path, default=Path("output/review-queue.json"))
    parser.add_argument("--md-output", type=Path, default=Path("output/review-queue.md"))
    args = parser.parse_args()
    queue = build_queue(read_input(args.input))
    args.json_output.parent.mkdir(parents=True, exist_ok=True)
    args.md_output.parent.mkdir(parents=True, exist_ok=True)
    args.json_output.write_text(json.dumps(queue, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    args.md_output.write_text(render_markdown(queue), encoding="utf-8")
    print(f"Wrote {queue['message_count']} review rows: {args.json_output}, {args.md_output}")


if __name__ == "__main__":
    main()
