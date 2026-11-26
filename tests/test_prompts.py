import unittest

from demo import demo_response
from prompts import build_messages


class StudyBuddyTests(unittest.TestCase):
    def test_creates_system_and_user_messages(self):
        messages = build_messages("Resumir", "Um texto de exemplo.")
        self.assertEqual([m["role"] for m in messages], ["system", "user"])
        self.assertIn("Um texto de exemplo.", messages[1]["content"])

    def test_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            build_messages("Resumir", "   ")

    def test_rejects_invalid_task(self):
        with self.assertRaises(ValueError):
            build_messages("Inexistente", "Texto")

    def test_demo_is_labeled(self):
        self.assertIn("não usa LLM", demo_response("Resumir", "Primeira frase. Segunda frase."))


if __name__ == "__main__":
    unittest.main()
