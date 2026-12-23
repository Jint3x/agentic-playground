"""Make research.pdf from README.md.

Usage: python build_pdf.py        (needs markdown, latex2mathml, Chrome and the font STIX)
"""
import pathlib
import re
import subprocess

import latex2mathml.converter
import markdown

HERE = pathlib.Path(__file__).resolve().parent
CSS = """
@font-face { font-family: Archivo; src: url(fonts/archivo.woff2); font-weight: 100 900; font-stretch: 62% 125%; }
@page { size: A4; margin: 17mm 0 18mm; @bottom-center { content: counter(page); font: 9pt Archivo; color: #5b5b72; } }
@page :first { margin-top: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; padding: 0 18mm; font: 450 10pt/1.44 Archivo, sans-serif; color: #15153a; }
header { margin: 0 -18mm 5mm; padding: 13mm 18mm 7mm; background: #ffdd4a; }
h1, h2, h3 { line-height: 1.15; break-after: avoid; text-wrap: balance; }
header h1 { margin: 0 0 4mm; max-width: 150mm; font-size: 33pt; font-weight: 760; font-stretch: 76%; line-height: 1; }
header p { margin: 0; }
h1 { margin: 7mm 0 2.5mm; font-size: 21pt; font-weight: 740; font-stretch: 80%; }
h1.part { margin-top: 11mm; }
h2 { margin: 7mm 0 2mm; font-size: 14pt; font-weight: 700; }
p, ul, ol { margin: 0 0 2.6mm; orphans: 3; widows: 3; }
ul, ol { padding-left: 5.5mm; }
li { margin-bottom: 1.1mm; }
a { color: #1f3fd0; text-decoration-thickness: .5px; text-underline-offset: 2px; }
strong { font-weight: 680; }
code { font: 9.2pt ui-monospace, "DejaVu Sans Mono", monospace; font-size: .86em; }
blockquote { margin: 4mm 0; padding: 3mm 4mm; background: #f1f1f6; border-radius: 2mm; }
blockquote p { margin: 0; }
table { width: 100%; margin: 3mm 0 5mm; border-collapse: collapse; font-size: 9.4pt; line-height: 1.4; }
th, td { padding: 1.35mm 3mm 1.35mm 0; border-bottom: .3mm solid #d8d8e2; text-align: left; vertical-align: top; }
th { border-bottom-color: #15153a; font-weight: 680; }
table, tr { break-inside: avoid; }
p:has(+ table) { break-after: avoid; }
figure { margin: 4mm 0 5mm; break-inside: avoid; }
figure img { display: block; width: 100%; }
figure:has([src*=ingredients]) { width: 62%; margin-top: 3mm; }
figcaption { margin-top: 2mm; font-size: 9pt; color: #5b5b72; }
math { font-family: STIX, math; }
math[display=block] { margin: 3mm 0 4mm; font-size: 11.5pt; }
"""


def formula(text, display):
    return latex2mathml.converter.convert(text.strip(), display=display)


def main():
    text = (HERE / "README.md").read_text()
    text = text.replace(" This paper is also a [PDF](research.pdf).", "").replace("\n---\n", "\n")
    formulas = []

    def keep(found, display):
        formulas.append(formula(found[1], display))
        return f"FORMULA{len(formulas) - 1}END"

    text = re.sub(r"```math\n(.*?)```", lambda found: keep(found, "block"), text, flags=re.S)
    text = re.sub(r"\$([^$\n]+)\$", lambda found: keep(found, "inline"), text)
    # GitHub starts a list right after a line of text, this Markdown library only after an empty line.
    text = re.sub(r"(?m)^(?![-\d|>])(.+)\n(?=- |1\. )", r"\1\n\n", text)
    page = markdown.markdown(text, extensions=["tables", "toc", "sane_lists"])
    page = re.sub(r"<p>(<img[^>]+>)\s*<em>(.*?)</em></p>", r"<figure>\1<figcaption>\2</figcaption></figure>", page, flags=re.S)
    page = re.sub(r"<p>FORMULA(\d+)END</p>|FORMULA(\d+)END", lambda found: formulas[int(found[1] or found[2])], page)
    # The PDF travels without the other files, so links to them become plain text.
    page = re.sub(r'<a href="(?!http|#)[^"]*">(.*?)</a>', r"\1", page)
    page = re.sub(r'<h1 id="part', '<h1 class="part" id="part', page)
    start = page.index("<p>It replaces")
    title = re.search(r"<h1[^>]*>(.*?)</h1>", page)[1]
    source = HERE / "research.html"
    source.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{CSS}</style><header>{page[:start]}</header>{page[start:]}</html>')
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={HERE / 'research.pdf'}", source.as_uri()],
                   check=True, capture_output=True, timeout=120)
    source.unlink()


if __name__ == "__main__":
    main()
