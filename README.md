# Syngen

**Phase One** of a synthetic data generation system. Uses LLMs (via Hugging Face Inference API) to generate structured synthetic data from schema definitions.

## Project Structure

```
syngen/
├── main.py                 # CLI entry point
├── pyproject.toml          # Project config & dependencies
├── uv.lock                 # Locked dependency versions
├── .python-version         # Python version (3.12+)
├── .env                    # Environment variables (HF_API_TOKEN)
├── .gitignore
└── syngen/
    └── core/
        ├── __init__.py
        ├── engine.py       # SyntheticDataEngine – main orchestration
        ├── hf_client.py    # HuggingFaceClient – API wrapper
        ├── prompts.py      # Prompt templates for generation
        └── types.py        # GenerationRequest & GenerationResult
```

## Core Components

### `engine.py` – SyntheticDataEngine

Main entry point for synthetic data generation. Accepts a `GenerationRequest`, builds a prompt, calls the Hugging Face API, and returns a `GenerationResult`.

- `generate(request: GenerationRequest) -> GenerationResult`

### `hf_client.py` – HuggingFaceClient

Wrapper for the Hugging Face Inference API. Requires `HF_API_TOKEN` in the environment.

- `generate(prompt: str, temperature: float = 0.7) -> dict`

### `prompts.py` – base_synthetic_prompt

Returns a prompt string for synthetic data generation based on schema and row count.

- `base_synthetic_prompt(schema: dict, num_rows: int) -> str`

### `types.py` – Data Models

- **GenerationRequest**: `schema`, `num_rows`, `model`, `temperature`
- **GenerationResult**: `rows`, `raw_response`

## Setup

1. **Install dependencies** (using uv):

   ```bash
   uv sync
   ```

2. **Configure environment** – create a `.env` file:

   ```
   HF_API_TOKEN=your_huggingface_token
   ```

3. **Run**:

   ```bash
   python main.py
   ```

## Dependencies

- `httpx`
- `pandas`
- `python-dotenv`
- `requests`

Requires Python 3.12+.

## Phase One Scope

- Basic project layout and core modules
- Hugging Face API client integration
- Request/response types for generation
- Engine orchestration (with placeholder parsing)
- Prompt template scaffolding
