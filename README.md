# prompt_engineering_project

A CLI tool that takes a messy or undocumented code file and returns a refactored version that follows SOLID principles and includes comprehensive documentation (docstrings / JSDoc).

---

## Requirements

- Python 3.10+
- An [OpenAI API key](https://platform.openai.com/api-keys)

---

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/sebasWondr/prompt_engineering_project.git
cd prompt_engineering_project

# 2. Install dependencies
pip install -r requirements.txt

# 3. Export your OpenAI API key
export OPENAI_API_KEY=sk-...
```

---

## Usage

```bash
python main.py <input_file> [--output <output_file>] [--model <model_name>]
```

### Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `input` | Yes | Path to the code file you want to refactor |
| `--output`, `-o` | No | Path for the output file. Defaults to `<input_name>_refactored<ext>` |
| `--model`, `-m` | No | OpenAI model to use. Defaults to `gpt-4o` |

### Examples

```bash
# Basic usage — output written to my_script_refactored.py
python main.py my_script.py

# Specify a custom output path
python main.py my_script.py --output clean_script.py

# Use a different model (e.g. gpt-4o-mini for lower cost)
python main.py my_script.py --model gpt-4o-mini

# Works with JavaScript too
python main.py app.js --output app_clean.js
```

---

## Supported Languages

The tool detects the language from the file extension and informs the model. Supported extensions: `.py`, `.js`, `.ts`, `.java`, `.cs`, `.go`, `.rb`, `.php`, `.cpp`, `.c`.

---

## Examples Folder

The `examples/` folder contains before/after samples showing what the tool produces:

```
examples/
├── before/
│   ├── data_processor.py   # messy Python CSV processor
│   └── stats.js            # cryptic JavaScript stats functions
└── after/
    ├── data_processor.py   # refactored with SOLID classes and docstrings
    └── stats.js            # split into focused, JSDoc-documented functions
```
