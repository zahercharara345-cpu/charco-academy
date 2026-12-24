"""Optional: read a real invoice with Claude. Not graded and not needed for the tests.

Setup (once):
    pip install anthropic
    ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart

Run:
    python read_with_claude.py invoices/inv_001.txt
    python read_with_claude.py photo_of_invoice.jpg

Each call costs money. Never send real supplier bank details or staff data while practising:
the script redacts text invoices, but it cannot redact a photo.
"""

import base64
import json
import sys
from pathlib import Path

import anthropic

from invoice_ai import INVOICE_SCHEMA, build_prompt, load_catalog, review

MODEL = "claude-opus-5-6"


def read_invoice(path):
    catalog = load_catalog()
    names = [item["name"] for item in catalog.values()]
    path = Path(path)
    if path.suffix.lower() in (".jpg", ".jpeg", ".png"):
        media = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
        content = [
            {"type": "image", "source": {"type": "base64", "media_type": media,
                                         "data": base64.standard_b64encode(path.read_bytes()).decode()}},
            {"type": "text", "text": build_prompt("(see the attached photo)", names)},
        ]
    else:
        content = build_prompt(path.read_text(encoding="utf-8"), names)

    client = anthropic.Anthropic()
    response = client.beta.messages.create(
        model=MODEL,
        max_tokens=16000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        output_config={"effort": "low", "format": {"type": "json_schema", "schema": INVOICE_SCHEMA}},
        messages=[{"role": "user", "content": content}],
    )
    if response.stop_reason != "end_turn":
        raise SystemExit(f"no usable answer: {response.stop_reason}")
    text = next(b.text for b in reversed(response.content) if b.type == "text")
    print(f"tokens in {response.usage.input_tokens}, out {response.usage.output_tokens}")
    return text, catalog


if __name__ == "__main__":
    answer, catalog = read_invoice(sys.argv[1])
    print(json.dumps(json.loads(answer), indent=2))
    print(review(answer, catalog))
