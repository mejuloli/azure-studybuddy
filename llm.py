"""Integração com Azure OpenAI. A chave fica somente no .env."""
import os

from openai import AzureOpenAI, OpenAI

from prompts import build_messages


class ConfigurationError(ValueError):
    pass


def is_configured() -> bool:
    required = (
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_DEPLOYMENT",
    )
    return all(os.getenv(key, "").strip() for key in required) and not os.getenv(
        "AZURE_OPENAI_API_KEY", ""
    ).startswith("COLE_")


def generate(task: str, content: str) -> str:
    """Chama um deployment do Azure OpenAI e devolve apenas o texto."""
    messages = build_messages(task, content)
    if not is_configured():
        raise ConfigurationError("Configure as variáveis do Azure OpenAI no arquivo .env.")

    client = AzureOpenAI(
        azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"],
        api_key=os.environ["AZURE_OPENAI_API_KEY"],
        api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-10-21"),
        timeout=30.0,
        max_retries=1,
    )
    response = client.chat.completions.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],  # Azure usa o NOME do deployment
        messages=messages,
    )
    return response.choices[0].message.content or "O modelo não retornou texto."


def generate_local(task: str, content: str) -> str:
    """Gera uma resposta usando o Ollama local."""
    messages = build_messages(task, content)

    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # Valor fictício exigido pelo SDK
        timeout=120.0,
    )

    response = client.chat.completions.create(
        model="llama3.2:1b",
        messages=messages,
        temperature=0.3,
    )

    return response.choices[0].message.content or "Sem resposta."
