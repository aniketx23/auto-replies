import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.auto_replies import build_queue, classify, main, read_input, render_markdown, references

DATA = Path("data/client-inbox.json")


class QueueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = read_input(DATA)
        cls.queue = build_queue(cls.data)
        cls.rows = {row["message_id"]: row for row in cls.queue["rows"]}

    def test_complete_repeatable_and_no_sensitive_body(self):
        expected = [message["id"] for message in self.data["inbox"]]
        actual = [row["message_id"] for row in self.queue["rows"]]
        self.assertEqual(len(actual), 24)
        self.assertCountEqual(actual, expected)
        self.assertEqual(len(set(actual)), 24)
        first = json.dumps(self.queue, sort_keys=True, ensure_ascii=False)
        second = json.dumps(build_queue(read_input(DATA)), sort_keys=True, ensure_ascii=False)
        self.assertEqual(first, second)
        self.assertEqual(render_markdown(self.queue), render_markdown(build_queue(read_input(DATA))))
        self.assertNotIn("4521 8890 1234", first)
        self.assertNotIn("90000 11223", first)
        for row in self.queue["rows"]:
            self.assertTrue(row["reason"])
            self.assertTrue(row["source_evidence"])

    def test_main_writes_matching_artifacts(self):
        with tempfile.TemporaryDirectory() as directory:
            json_output = Path(directory) / "review-queue.json"
            markdown_output = Path(directory) / "review-queue.md"
            argv = [
                "auto_replies",
                "--input",
                str(DATA),
                "--json-output",
                str(json_output),
                "--md-output",
                str(markdown_output),
            ]
            with patch("sys.argv", argv):
                main()
            self.assertEqual(json.loads(json_output.read_text()), self.queue)
            self.assertEqual(markdown_output.read_text(), render_markdown(self.queue))

    def test_safety_privacy_complaints_and_arrivals_precede_status(self):
        ticket = {row["ticket"]: row for row in self.data["open_tickets_export"]["tickets"]}
        message = {"id": "x", "received": "2026-12-11T11:00:00+05:30", "subject": "Status SR-40133", "body": "Burning smell. Is it safe to use?"}
        row = classify(message, ticket, self.data["open_tickets_export"]["exported_at"])
        self.assertEqual((row["category"], row["action"], row["matched_ticket"]), ("safety", "escalate", "SR-40133"))
        self.assertIsNone(row["reply_draft"])
        for mid, category in (("m04", "visit_issue"), ("m08", "privacy"), ("m17", "visit_issue"), ("m20", "complaint"), ("m03", "complaint")):
            self.assertEqual((self.rows[mid]["category"], self.rows[mid]["action"]), (category, "escalate"))
            self.assertIsNone(self.rows[mid]["reply_draft"])

    def test_ticket_matching_is_exact_and_normalized(self):
        self.assertEqual(references("sr 40133"), ["SR-40133"])
        self.assertEqual(references("SR-40144X"), [])
        self.assertEqual(references("SR-40144_foo"), [])
        self.assertEqual(self.rows["m24"]["matched_ticket"], "SR-40133")
        for mid in ("m14", "m21"):
            self.assertIsNone(self.rows[mid]["matched_ticket"])
            self.assertIsNone(self.rows[mid]["reply_draft"])
        self.assertEqual(self.rows["m14"]["ticket_references"], ["SR-4011"])

    def test_sort_is_chronological_across_timezones(self):
        sample = dict(self.data)
        sample["inbox"] = [
            {"id": "later", "received": "2026-12-11T04:00:00+00:00", "subject": "hello", "body": "hello"},
            {"id": "earlier", "received": "2026-12-11T09:00:00+05:30", "subject": "hello", "body": "hello"},
        ]
        ordered = [row["message_id"] for row in build_queue(sample)["rows"]]
        self.assertEqual(ordered, ["earlier", "later"])

    def test_refund_has_no_draft_without_order_evidence(self):
        for mid in ("m02", "m18"):
            row = self.rows[mid]
            self.assertEqual((row["category"], row["action"]), ("refund", "escalate"))
            self.assertIsNone(row["reply_draft"])
            self.assertIn("no order, return, or refund records", row["reason"])


if __name__ == "__main__":
    unittest.main()
