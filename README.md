# MD to PDF Converter

This project is a generic Markdown to PDF converter. It reads all `.md` files in the current directory and uses Playwright to generate high-quality `.pdf` files from them.

## Prerequisites

- [Python >= 3.14](https://www.python.org/downloads/)
- [uv](https://docs.astral.sh/uv/) (Astral package and project manager)

## Setup

With `uv` installed, setting up the virtual environment and all dependencies (including dev tools) is done in a single command:

1. **Install dependencies and create virtual environment**:

   ```bash
   uv sync
   ```

2. **Install Playwright browser binaries**:
   The script requires Chromium to render the PDFs:

   ```bash
   uv run playwright install chromium
   ```

## Usage

You can convert all Markdown files in a folder or target a specific `.md` file directly:

- **Convert a specific `.md` file**:

  ```bash
  uv run python main.py "/path/to/file.md"
  ```

- **Convert all `.md` files in a folder**:

  ```bash
  uv run python main.py "/path/to/folder"
  ```

- **Convert all `.md` files in the current directory**:

  ```bash
  uv run python main.py
  ```

The generated `.pdf` files are created alongside their corresponding `.md` files.

---

## Code Quality & Verification (Astral Stack)

This project strictly enforces code standards using **Ruff** (linting and formatting) and **Ty** (static type checking).

### 1. Linting & Formatting (Ruff)

- **Check for lint errors**:

  ```bash
  uv run ruff check .
  ```

- **Automatically fix lint errors**:

  ```bash
  uv run ruff check --fix .
  ```

- **Format code**:

  ```bash
  uv run ruff format .
  ```

- **Check formatting without modifying files**:

  ```bash
  uv run ruff format --check .
  ```

### 2. Type Checking (Ty)

- **Run strict type checking**:

  ```bash
  uv run ty check
  ```

- **Check a specific file**:

  ```bash
  uv run ty check main.py
  ```
