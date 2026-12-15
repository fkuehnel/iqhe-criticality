"""Typeset the six sections of note.md, one per page, with bundled fonts."""
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    body = subprocess.check_output(
        ["pandoc", "--fail-if-warnings", "--from=markdown+tex_math_dollars-auto_identifiers",
         "--to=typst", "--wrap=none", "note.md"], cwd=ROOT, encoding="utf-8")
    pages = re.split(r"(?m)(?=^= )", body.strip())[1:]
    if len(pages) != 6 or r"\$" in body:
        raise ValueError("Check the six section headings and math delimiters in note.md.")
    layout = (ROOT / "typeset/layout.typ").read_text(encoding="utf-8")
    full = layout + "\n" + "\n#pagebreak()\n".join(pages)
    full += '\n#context { assert(counter(page).final().first() == 6, message: "Expected six pages") }\n'
    with tempfile.TemporaryDirectory(dir=ROOT) as directory:
        source = Path(directory, "note.typ")
        source.write_text(full.replace('image("figures/', 'image("/figures/'), encoding="utf-8")
        output = Path(directory, "note.pdf")
        subprocess.run(["typst", "compile", "--root", ".", "--ignore-system-fonts",
                        "--creation-timestamp", "1797292800", str(source), str(output)],
                       cwd=ROOT, check=True)
        output.replace(ROOT / "note.pdf")


if __name__ == "__main__":
    main()
