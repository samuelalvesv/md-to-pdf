from __future__ import annotations

import re
from asyncio import run
from pathlib import Path

from markdown import markdown
from playwright.async_api import async_playwright

BASE_CSS = """
@page {
  size: A4;
  margin: 15mm;
}

* {
  box-sizing: border-box;
}

body {
  font-family: Arial, Helvetica, sans-serif;
  font-size: 11pt;
  line-height: 1.35;
  color: #222;
  margin: 0;
  padding: 0;
}

h1, h2, h3, h4 {
  font-weight: 700;
}

h1 {
  margin: 0 0 0.3em 0;
  font-size: 22pt;
  text-align: center;
}

h2 {
  margin: 0 0 0.2em 0;
  font-size: 14pt;
}

h3 {
  margin: 0 0 0.1em 0;
  font-size: 12.5pt;
}

h4 {
  margin: 0 0 0.05em 0;
  font-size: 12.5pt;
}

p {
  margin: 0 0 0.2em 0;
  text-align: justify;
}

ul {
  margin: 0.2em 0 0.6em 1.1em;
  padding: 0;
}

li {
  margin: 0 0 0.2em 0;
  text-align: justify;
}

a {
  color: inherit;
  text-decoration: none;
}
"""


def build_html(md_text: str) -> str:
    """Converte Markdown em um HTML completo pronto para impressão em PDF."""
    cleaned_md = re.sub(r"<br\s*/?>\n", "\n", md_text, flags=re.IGNORECASE)
    body = markdown(cleaned_md, extensions=["extra", "nl2br"])
    return f"""<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <style>{BASE_CSS}</style>
  </head>
  <body>
    {body}
  </body>
</html>
"""


IGNORE_FILES = {"README.md", "AGENTS.md"}


async def convert_all_markdown(target: str | None = None) -> None:
    target_path = Path(target) if target else Path()

    if target_path.is_file():
        if target_path.suffix.lower() != ".md":
            print(f"O arquivo {target_path.name} não é um arquivo .md.")
            return
        md_files = [target_path]
    elif target_path.is_dir():
        md_files = [f for f in sorted(target_path.glob("*.md")) if f.name not in IGNORE_FILES]
    else:
        print(f"Caminho não encontrado: {target_path}")
        return

    if not md_files:
        print("Nenhum arquivo .md encontrado.")
        return

    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()

        for md_file in md_files:
            md_path = md_file.resolve()
            html = build_html(md_path.read_text(encoding="utf-8"))
            await page.set_content(
                html,
                wait_until="networkidle",
            )

            pdf_path = md_path.with_suffix(".pdf")
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                print_background=True,
                margin={"top": "15mm", "bottom": "15mm", "left": "15mm", "right": "15mm"},
            )
            print(f"Gerado: {pdf_path.name}")

        await browser.close()


if __name__ == "__main__":
    import sys

    target_arg = sys.argv[1] if len(sys.argv) > 1 else None
    run(convert_all_markdown(target_arg))

