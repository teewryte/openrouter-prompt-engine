import os
import sys
import requests
from dotenv import load_dotenv


def call_llm_api(prompt: str) -> str:
    """
    Send prompt to OpenRouter Chat Completions API and return text output.
    """
    script_dir = os.path.dirname(os.path.abspath(__file__))
    env_path = os.path.join(script_dir, ".env")
    load_dotenv(env_path)

    api_key = os.getenv("OPENROUTER_API_KEY")
    model_name = os.getenv("MODEL_NAME")

    if not api_key:
        raise EnvironmentError("Missing OPENROUTER_API_KEY in .env")
    if not model_name:
        raise EnvironmentError("Missing MODEL_NAME in .env")

    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model_name,
        "messages": [{"role": "user", "content": prompt}],
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        raise RuntimeError(f"OpenRouter error {response.status_code}: {response.text}")

    data = response.json()
    return data["choices"][0]["message"]["content"]


def main() -> None:
    # Use CLI argument if provided, otherwise ask the user interactively
    if len(sys.argv) >= 2:
        prompt = " ".join(sys.argv[1:])
    else:
        prompt = input("Enter your prompt: ").strip()

    if not prompt:
        print("Error: prompt cannot be empty.", file=sys.stderr)
        sys.exit(1)

    print("\nThinking...\n")

    try:
        answer = call_llm_api(prompt)
        print("Response:")
        print("-" * 40)
        print(answer)
        print("-" * 40)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()