from battery_ai.config.settings import settings
from battery_ai.dataset_generation.implementations.ollama_client import (
    OllamaClient,
)
from battery_ai.dataset_generation.schema.prompt import Prompt
from battery_ai.exceptions import LLMClientError


def main() -> None:
    """
    Demonstrate sending a prompt to a local Ollama model.
    """

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message=(
            "You are a helpful AI assistant. "
            "Answer concisely."
        ),
        user_message=(
            "In one sentence, explain what a lithium-ion battery is."
        ),
    )

    print("Sending prompt to Ollama...\n")

    try:
        response = client.generate(prompt)

    except LLMClientError as exc:
        print(f"Error: {exc}")
        return

    print("Model response:\n")
    print(response)


if __name__ == "__main__":
    main()