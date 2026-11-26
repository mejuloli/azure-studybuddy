import unittest
from prompts import TASKS, build_messages


class AutomationTests(unittest.TestCase):

    def test_automation_task_exists(self):
        self.assertIn("Planejar automação", TASKS)

    def test_automation_prompt(self):
        messages = build_messages(
            "Planejar automação",
            "Quando um cliente enviar um formulário, avisar o gestor."
        )
        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(messages[1]["role"], "user")
        self.assertIn("Power Automate", messages[1]["content"])

    def test_empty_process_is_rejected(self):
        with self.assertRaises(ValueError):
            build_messages("Planejar automação", "   ")


if __name__ == "__main__":
    unittest.main()
