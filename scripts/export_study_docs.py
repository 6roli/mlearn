#!/usr/bin/env python3
"""Export PDF and DOCX study materials to searchable Markdown."""
from pathlib import Path
import argparse
import fitz
from docx import Document

SKIP = {".git", ".github", ".venv", "venv", "node_modules", "material_text"}

def pdf_to_md(path):
    lines = [f"# {path.name}", ""]
    with fitz.open(path) as pdf:
        for n, page in enumerate(pdf, 1):
            lines.extend([f"## Page {n}", "", page.get_text(sort=True).strip() or "[No extractable text; scanned page or image]", ""])
    return "\n".join(lines)

def docx_to_md(path):
    doc = Document(path)
    lines = [f"# {path.name}", ""]
    for block in doc.element.body:
        if block.tag.endswith("}p"):
            from docx.text.paragraph import Paragraph
            p = Paragraph(block, doc)
            if p.text.strip():
                lines.append(p.text.strip())
                lines.append("")
        elif block.tag.endswith("}tbl"):
            from docx.table import Table
            table = Table(block, doc)
            for row in table.rows:
                cells = [c.text.replace("\n", " / ").replace("|", "\\|") for c in row.cells]
                lines.append("| " + " | ".join(cells) + " |")
            lines.append("")
    return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.add_argument("--out", default="material_text")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    out = (root / args.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    count = 0
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".pdf", ".docx"}:
            continue
        relative = path.relative_to(root)
        if any(part in SKIP or part.startswith(".") for part in relative.parts):
            continue
        target = out / relative.with_suffix(relative.suffix + ".md")
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            content = pdf_to_md(path) if path.suffix.lower() == ".pdf" else docx_to_md(path)
            target.write_text(content, encoding="utf-8")
            count += 1
            print(f"Converted: {relative}")
        except Exception as exc:
            print(f"WARNING: {relative}: {exc}")
    print(f"Converted {count} documents")

if __name__ == "__main__":
    main()
