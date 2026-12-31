import unittest

from app import extract, needs_review

class ExtractTests(unittest.TestCase):
    def test_item_with_due_date(self):
        self.assertEqual(
            extract("Riya will send the report by Friday."),
            [{"owner": "Riya", "task": "send the report", "due": "Friday"}],
        )
    def test_flags_unclear_task(self):
        line = "Can you send the report, Riya?"
        self.assertEqual(needs_review(line), [line])

    def test_item_without_due_date(self):
        self.assertIsNone(extract("Action: Aman to book the room")[0]["due"])

    def test_ignores_other_lines(self):
        self.assertEqual(extract("We will discuss it later."), [])

    def test_rejects_invalid_input(self):
        for bad in ("", "   ", None):
            with self.assertRaises(ValueError):
                extract(bad)


if __name__ == "__main__":
    unittest.main()