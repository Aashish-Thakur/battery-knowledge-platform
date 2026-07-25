from battery_ai.config.settings import settings
from battery_ai.dataset_generation.implementations.ollama_client import (
    OllamaClient,
)
from battery_ai.dataset_generation.schema.prompt import Prompt


def main() -> None:

    client = OllamaClient(settings)

    prompt = Prompt(
        system_message=(
            "You are a helpful assistant. "
            "Answer concisely."
        ),
        user_message=(
            "In one sentence, explain what a lithium-ion battery is."
        ),
    )

    print("Sending prompt to Ollama...\n")

    response = client.generate(prompt)

    print("Model response:\n")
    print(response)


if __name__ == "__main__":
    main()