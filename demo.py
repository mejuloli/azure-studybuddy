"""Prévia local, sem modelo de IA. Apenas para testar a interface."""
import re


def demo_response(task: str, content: str) -> str:
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", content) if s.strip()]
    chosen = sentences[:5]
    if task == "Resumir":
        return "**Modo demonstração — não usa LLM.**\n\n" + "\n".join(f"- {s}" for s in chosen)
    if task == "Explicar":
        return (
            "**Modo demonstração — não usa LLM.**\n\n"
            "Aqui estão os primeiros trechos do seu texto, sem interpretação automática:\n\n"
            + "\n".join(f"- {s}" for s in chosen)
        )
    if task == "Criar perguntas":
        return (
            "**Modo demonstração — não usa LLM.**\n\n"
            "1. Qual é a ideia central do texto?\n"
            "2. Quais são os conceitos mais importantes?\n"
            "3. Que exemplos podem ilustrar o assunto?\n\n"
            "*Estas são perguntas genéricas; ative o Azure OpenAI para gerar perguntas específicas e gabarito.*"
        )
    raise ValueError("Tarefa inválida")
