# OpenRouter LLM CLI

A minimal Python CLI tool that sends prompts to any LLM via the [OpenRouter](https://openrouter.ai) API and prints the response to your terminal.

---

## Features

- Accepts any user prompt as a command-line argument
- Calls any model available on OpenRouter (swap models via an environment variable)
- Returns and prints the LLM's response to the console
- Zero hardcoded secrets — fully driven by environment variables

---

## Project Structure

```
.
├── main.py        # Core function + CLI entry point
├── .env           # Your secrets (never committed to Git)
├── .gitignore     # Ensures .env is excluded from version control
└── README.md
```

---

## Prerequisites

- Python 3.8+
- A free [OpenRouter](https://openrouter.ai) account and API key

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/teewryte/openrouter-prompt-engine.git
cd openrouter-prompt-engine
```

### 2. Install dependencies

```bash
pip install requests python-dotenv
```

### 3. Configure environment variables

Create a `.env` file in the project root:

```env
OPENROUTER_API_KEY=sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxx
MODEL_NAME=meta-llama/llama-3.1-8b-instruct:free
```


| Variable             | Description                                                                            |
| -------------------- | -------------------------------------------------------------------------------------- |
| `OPENROUTER_API_KEY` | Your API key from [openrouter.ai/keys](https://openrouter.ai/keys)                     |
| `MODEL_NAME`         | The model identifier to use (see [openrouter.ai/models](https://openrouter.ai/models)) |


> **Never commit your `.env` file.** It is listed in `.gitignore` and should stay local to your machine.

---

## Usage

```bash
python main.py "<your prompt>"
```

### Example

```bash
python main.py "What is the capital of France?"
# → Paris is the capital of France.
```

---

## How It Works

The core of the project is a single reusable function:

```python
def call_llm_api(prompt: str) -> str:
    ...
```

It reads your credentials from environment variables, sends the prompt to the OpenRouter `/v1/chat/completions` endpoint, and returns the model's response text. The `main()` function wraps this for CLI use via `sys.argv`.

---

## Switching Models

You can use any model listed on [openrouter.ai/models](https://openrouter.ai/models) — just update `MODEL_NAME` in your `.env`:

```env
# Free options
MODEL_NAME=nvidia/nemotron-nano-12b-v2-vl:free
MODEL_NAME=meta-llama/llama-3.1-8b-instruct:free
MODEL_NAME=minimax/minimax-m2.5:free
MODEL_NAME=nvidia/nemotron-3-nano-30b-a3b:free
MODEL_NAME=mistralai/mistral-7b-instruct:free
MODEL_NAME=google/gemma-3-4b-it:free

# Paid options
MODEL_NAME=openai/gpt-4o
MODEL_NAME=anthropic/claude-sonnet-4-5
```

No code changes required.

---

## Environment Variable Reference


| Variable             | Required | Example Value                           |
| -------------------- | -------- | --------------------------------------- |
| `OPENROUTER_API_KEY` | ✅ Yes    | `sk-or-v1-abc123...`                    |
| `MODEL_NAME`         | ✅ Yes    | `meta-llama/llama-3.1-8b-instruct:free` |


---

## License

MIT