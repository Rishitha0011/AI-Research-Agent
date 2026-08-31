"""Utility & helper functions."""

from langchain_core.language_models import BaseChatModel
from langchain_core.messages import BaseMessage
from langchain_ollama import ChatOllama


def get_message_text(msg: BaseMessage) -> str:
    """Get the text content of a message."""
    content = msg.content

    if isinstance(content, str):
        return content

    elif isinstance(content, dict):
        return content.get("text", "")

    else:
        txts = [
            c if isinstance(c, str) else (c.get("text") or "")
            for c in content
        ]
        return "".join(txts).strip()


def load_chat_model(fully_specified_name: str) -> BaseChatModel:
    """Load an Ollama chat model."""

    if not fully_specified_name.startswith("ollama/"):
        raise ValueError(
            "This project is configured to use Ollama. "
            "Use a model name such as ollama/qwen2.5-coder:7b."
        )

    model_name = fully_specified_name.split("/", maxsplit=1)[1]

    return ChatOllama(
        model=model_name,
        temperature=0,
    )