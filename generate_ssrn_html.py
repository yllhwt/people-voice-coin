"""Convert the SSRN English paper markdown to HTML and PDF."""
import re, markdown, subprocess, os

INPUT = "d:/aaaaa/民声币_English_Paper_SSRN.md"
HTML_OUT = "d:/aaaaa/People_Voice_Coin_SSRN.html"
PDF_OUT = "d:/aaaaa/People_Voice_Coin_SSRN.pdf"

with open(INPUT, "r", encoding="utf-8") as f:
    md_text = f.read()

md = markdown.Markdown(extensions=["extra", "codehilite"])
html_body = md.convert(md_text)

def replace_math(text):
    text = re.sub(r'\$\$\s*(.+?)\s*\$\$', r'<div class="math-display">\1</div>', text, flags=re.DOTALL)
    text = re.sub(r'\$(.+?)\$', r'<span class="math-inline">\1</span>', text)
    return text

html_body = replace_math(html_body)

html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>The People's Voice Coin: Blockchain-Based Decision Quantification and Nebulized Power Architecture</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<style>
  @page {{ size: A4; margin: 2.5cm 2cm; @bottom-center {{ content: counter(page); font-size: 9pt; font-family: "Times New Roman", serif; }} }}
  * {{ box-sizing: border-box; }}
  body {{ font-family: "Times New Roman", "STIX Two Text", "Noto Serif", serif; font-size: 11pt; line-height: 1.6; color: #000; max-width: 800px; margin: 0 auto; padding: 20px; text-align: justify; hyphens: auto; }}
  h1 {{ font-size: 16pt; font-weight: bold; text-align: center; margin-top: 0; margin-bottom: 4pt; }}
  h2 {{ font-size: 13pt; font-weight: bold; margin-top: 24pt; margin-bottom: 10pt; page-break-after: avoid; }}
  h3 {{ font-size: 11.5pt; font-weight: bold; margin-top: 18pt; margin-bottom: 8pt; page-break-after: avoid; }}
  h4 {{ font-size: 11pt; font-weight: bold; font-style: italic; margin-top: 14pt; margin-bottom: 6pt; page-break-after: avoid; }}
  p {{ margin: 6pt 0; text-indent: 1.5em; }}
  p:first-of-type, h1 + p, h2 + p, h3 + p, h4 + p, hr + p {{ text-indent: 0; }}
  hr {{ border: none; border-top: 1px solid #999; margin: 16pt 0; }}
  strong {{ font-weight: bold; }} em {{ font-style: italic; }}
  blockquote {{ margin: 10pt 20pt; font-style: italic; border-left: 3px solid #666; padding-left: 12pt; }}
  ul, ol {{ margin: 6pt 0; padding-left: 24pt; }} li {{ margin: 2pt 0; }}
  table {{ border-collapse: collapse; width: 100%; margin: 12pt 0; font-size: 9.5pt; page-break-inside: avoid; }}
  table th {{ background: #e8e8e8; font-weight: bold; padding: 4pt 6pt; border: 1px solid #999; text-align: left; }}
  table td {{ padding: 3pt 6pt; border: 1px solid #999; vertical-align: top; }}
  .math-display {{ display: block; text-align: center; margin: 12pt 0; font-size: 11pt; }}
  .math-inline {{ font-size: 11pt; }}
  code {{ font-family: "Courier New", monospace; font-size: 9.5pt; }}
  pre {{ background: #f5f5f5; padding: 8pt; border: 1px solid #ddd; font-size: 9pt; overflow-x: auto; page-break-inside: avoid; }}
  @media print {{ body {{ padding: 0; max-width: none; }} h2 {{ page-break-before: always; }} h2:first-of-type {{ page-break-before: avoid; }} table {{ page-break-inside: avoid; }} pre {{ page-break-inside: avoid; }} }}
  @media screen {{ body {{ background: #fff; box-shadow: 0 0 20px rgba(0,0,0,0.1); margin: 20px auto; padding: 60px 70px; }} }}
</style>
</head>
<body>
""" + html_body + """
<script>
  renderMathInElement(document.body, {
    delimiters: [{left: "$$", right: "$$", display: true}, {left: "$", right: "$", display: false}],
    throwOnError: false
  });
</script>
</body>
</html>"""

with open(HTML_OUT, "w", encoding="utf-8") as f:
    f.write(html)

print(f"HTML written: {HTML_OUT}")

# Convert to PDF using Edge
edge = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
if os.path.exists(edge):
    file_url = "file:///" + HTML_OUT.replace("\\", "/")
    result = subprocess.run(
        [edge, "--headless", f"--print-to-pdf={PDF_OUT}", "--no-pdf-header-footer", "--disable-gpu", file_url],
        capture_output=True, text=True, timeout=60
    )
    if os.path.exists(PDF_OUT):
        size = os.path.getsize(PDF_OUT)
        print(f"PDF written: {PDF_OUT} ({size:,} bytes)")
    else:
        print(f"PDF not created. stderr: {result.stderr[:500]}")
else:
    print(f"Edge not found at {edge}")
