#!/usr/bin/env python3
"""Generate the printable HTML and downloadable PDF from the CV Markdown source."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "cv" / "Peter_Broman_CV.md"
HTML_OUTPUT = ROOT / "cv" / "cv.html"
PDF_OUTPUT = ROOT / "downloads" / "Peter_Broman_CV_EN.pdf"

CSS = """
@page { size: A4; margin: 10mm; }
* { box-sizing: border-box; }
body {
  margin: 0;
  color: #14253a;
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 8.35pt;
  line-height: 1.28;
}
h1 {
  margin: 0 0 0.8mm;
  color: #0d2035;
  font-size: 18pt;
  letter-spacing: -0.5pt;
}
h1 + p { margin-top: 0; }
h2 {
  margin: 4.6mm 0 1.8mm;
  padding-bottom: 0.9mm;
  border-bottom: 1.2pt solid #0ea5a4;
  color: #0d2035;
  font-size: 9.6pt;
  letter-spacing: 0.04em;
  text-transform: uppercase;
}
h3 {
  margin: 2.5mm 0 0.3mm;
  color: #102d46;
  font-size: 9.1pt;
  line-height: 1.2;
}
p { margin: 0 0 1.1mm; }
a { color: #087f7e; text-decoration: none; }
strong { color: #0d2035; }
ul { margin: 0.6mm 0 1.3mm; padding-left: 4.5mm; }
li { margin: 0.18mm 0; }
h3 + p em {
  color: #087f7e;
  font-size: 7.8pt;
  font-style: normal;
  font-weight: 700;
  letter-spacing: 0.03em;
}
.job {
  break-inside: avoid;
  page-break-inside: avoid;
}
.job h3 { margin-bottom: 0; }
.job > p:first-of-type { margin-top: 0; }
blockquote { display: none; }
header-meta { color: #536379; }
"""


def build() -> int:
    source = SOURCE.read_text(encoding="utf-8")
    body = markdown.markdown(source, extensions=["extra", "sane_lists"])

    # Keep each job/education block together when the PDF crosses a page.
    parts = re.split(r"(?=<h[23][ >])", body)
    wrapped: list[str] = []
    section_open = False
    for part in parts:
        if part.startswith("<h2"):
            if section_open:
                wrapped.append("</section>")
                section_open = False
            wrapped.append(part)
        elif part.startswith("<h3"):
            if section_open:
                wrapped.append("</section>")
            wrapped.append('<section class="job">' + part)
            section_open = True
        else:
            wrapped.append(part)
    if section_open:
        wrapped.append("</section>")
    body = "".join(wrapped)

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <title>Peter Broman – CV</title>
  <style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""
    HTML_OUTPUT.write_text(html, encoding="utf-8")

    PDF_OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    command = [
        "google-chrome",
        "--headless=new",
        "--no-sandbox",
        "--disable-gpu",
        "--no-pdf-header-footer",
        "--virtual-time-budget=1500",
        f"--print-to-pdf={PDF_OUTPUT}",
        HTML_OUTPUT.resolve().as_uri(),
    ]
    subprocess.run(command, check=True, capture_output=True, text=True)
    print(f"Wrote {HTML_OUTPUT.relative_to(ROOT)}")
    print(f"Wrote {PDF_OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(build())
