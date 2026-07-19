# Claude API Project

A minimal Python project for calling the Claude API using the `anthropic` Python client.

## Setup

1. Create a Python virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -U pip
pip install -e .
```

3. Copy `.env.example` to `.env` and add your API key:

```powershell
copy .env.example .env
```

4. Run the example script:

```powershell
python main.py
```

## Files

- `main.py` - example Claude API call
- `prompts.ipynb` - notebook for experimenting with prompt generation
- `.env.example` - environment variable template
- `pyproject.toml` - project metadata and dependencies
