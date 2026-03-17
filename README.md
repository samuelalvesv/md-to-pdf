# MD to PDF Converter

This project is a generic Markdown to PDF converter. It reads all `.md` files in the current directory and uses Playwright to generate high-quality `.pdf` files from them.

## Prerequisites

- [Python 3.14.x](https://www.python.org/downloads/)
- Playwright system dependencies

## Creating a Virtual Environment (Python 3.14.x)

To keep the dependencies isolated, it is highly recommended to use a virtual environment (`venv`). Follow these steps to set it up:

1. **Open your terminal** and navigate to the project directory:
   ```bash
   cd /path/to/project
   ```

2. **Create the virtual environment** using Python 3.14:
   ```bash
   python3.14 -m venv .venv
   ```
   *(If your default python command is already 3.14, you can just use `python -m venv .venv`)*

3. **Activate the virtual environment**:
   - On **macOS and Linux**:
     ```bash
     source .venv/bin/activate
     ```
   - On **Windows**:
     ```cmd
     .venv\Scripts\activate
     ```

## Installing Dependencies

With your virtual environment activated, you can install the dependencies listed in the `pyproject.toml` file.

1. **Upgrade `pip`** (recommended):
   ```bash
   pip install --upgrade pip
   ```

2. **Install the Python packages**:
   ```bash
   pip install .
   ```
   *(Alternatively, you can run `pip install markdown playwright`)*

2. **Install Playwright browsers**:
   The script requires Chromium to render the PDFs. Install it by running:
   ```bash
   playwright install chromium
   ```

## Usage

Simply place the `.md` files you wish to convert into the project's root folder and run the script:

```bash
python main.py
```

The script will iterate over all `.md` files and generate their `.pdf` counterparts.
