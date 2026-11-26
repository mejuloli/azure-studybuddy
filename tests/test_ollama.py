"""Testes da integração com Ollama, sem chamadas reais à API."""

import unittest
from unittest.mock import MagicMock, patch

from llm import generate_local


class TestOllama(unittest.TestCase):

    @patch("llm.OpenAI")
    def test_gera_resposta(self, mock_openai):
        client = MagicMock()
        mock_openai.return_value = client

        client.chat.completions.create.return_value.choices = [
            MagicMock(message=MagicMock(content="Resumo gerado!"))
        ]

        result = generate_local(
            "Resumir",
            "Uma API permite integrar aplicações.",
        )

        self.assertEqual(result, "Resumo gerado!")

        kwargs = client.chat.completions.create.call_args.kwargs
        self.assertEqual(kwargs["model"], "llama3.2:1b")
        self.assertTrue(kwargs["messages"])

    @patch("llm.OpenAI")
    def test_utiliza_api_local(self, mock_openai):
        client = MagicMock()
        mock_openai.return_value = client

        client.chat.completions.create.return_value.choices = [
            MagicMock(message=MagicMock(content="Explicação gerada!"))
        ]

        generate_local("Explicar", "O que é SQL?")

        kwargs = mock_openai.call_args.kwargs
        self.assertEqual(
            kwargs["base_url"],
            "http://localhost:11434/v1",
        )


if __name__ == "__main__":
    unittest.main()
