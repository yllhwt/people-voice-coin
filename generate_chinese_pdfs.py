"""Generate Chinese paper HTML and PDF for both original and SSRN versions."""
import re, markdown, subprocess, os

EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"

STYLE = """
  @page { size: A4; margin: 2.5cm 2cm; @bottom-center { content: counter(page); font-size: 9pt; font-family: "SimSun", serif; } }
  * { box-sizing: border-box; }
  body { font-family: "SimSun", "Noto Serif CJK SC", "Source Han Serif SC", serif; font-size: 11pt; line-height: 1.8; color: #000; max-width: 800px; margin: 0 auto; padding: 20px; text-align: justify; }
  h1 { font-size: 16pt; font-weight: bold; text-align: center; margin-top: 0; margin-bottom: 4pt; }
  h2 { font-size: 13pt; font-weight: bold; margin-top: 24pt; margin-bottom: 10pt; page-break-after: avoid; }
  h3 { font-size: 11.5pt; font-weight: bold; margin-top: 18pt; margin-bottom: 8pt; page-break-after: avoid; }
  h4 { font-size: 11pt; font-weight: bold; margin-top: 14pt; margin-bottom: 6pt; page-break-after: avoid; }
  p { margin: 6pt 0; text-indent: 2em; }
  p:first-of-type, h1 + p, h2 + p, h3 + p, h4 + p, hr + p, blockquote + p { text-indent: 0; }
  blockquote { margin: 10pt 20pt; border-left: 3px solid #666; padding-left: 12pt; color: #333; }
  blockquote p { text-indent: 0; }
  hr { border: none; border-top: 1px solid #999; margin: 16pt 0; }
  strong { font-weight: bold; } em { font-style: italic; }
  ul, ol { margin: 6pt 0; padding-left: 24pt; } li { margin: 2pt 0; }
  table { border-collapse: collapse; width: 100%; margin: 12pt 0; font-size: 9.5pt; page-break-inside: avoid; }
  table th { background: #e8e8e8; font-weight: bold; padding: 4pt 6pt; border: 1px solid #999; text-align: left; }
  table td { padding: 3pt 6pt; border: 1px solid #999; vertical-align: top; }
  .math-display { display: block; text-align: center; margin: 12pt 0; font-size: 11pt; }
  .math-inline { font-size: 11pt; }
  code { font-family: "Courier New", monospace; font-size: 9.5pt; }
  pre { background: #f5f5f5; padding: 8pt; border: 1px solid #ddd; font-size: 9pt; overflow-x: auto; page-break-inside: avoid; }
  @media print { body { padding: 0; max-width: none; } h2 { page-break-before: always; } h2:first-of-type { page-break-before: avoid; } table, pre { page-break-inside: avoid; } }
  @media screen { body { background: #fff; box-shadow: 0 0 20px rgba(0,0,0,0.1); margin: 20px auto; padding: 60px 70px; } }
"""

def build_html(md_path, html_path):
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()
    md = markdown.Markdown(extensions=["extra", "codehilite"])
    body = md.convert(md_text)
    body = re.sub(r'\$\$\s*(.+?)\s*\$\$', r'<div class="math-display">\1</div>', body, flags=re.DOTALL)
    body = re.sub(r'\$(.+?)\$', r'<span class="math-inline">\1</span>', body)
    html = f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><title>民声币论文</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"></script>
<style>{STYLE}</style></head><body>{body}
<script>renderMathInElement(document.body,{{delimiters:[{{left:"$$",right:"$$",display:true}},{{left:"$",right:"$",display:false}}],throwOnError:false}});</script>
</body></html>"""
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML: {html_path}")

def html_to_pdf(html_path, pdf_path):
    file_url = "file:///" + html_path.replace("\\", "/")
    r = subprocess.run([EDGE, "--headless", f"--print-to-pdf={pdf_path}", "--no-pdf-header-footer", "--disable-gpu", file_url],
                       capture_output=True, text=True, timeout=60)
    if os.path.exists(pdf_path):
        print(f"PDF: {pdf_path} ({os.path.getsize(pdf_path):,} bytes)")
    else:
        print(f"FAILED: {pdf_path} — {r.stderr[:300]}")

# Original Chinese paper
build_html("d:/aaaaa/民声币_学术论文.md", "d:/aaaaa/民声币_学术论文.html")
html_to_pdf("d:/aaaaa/民声币_学术论文.html", "d:/aaaaa/民声币_学术论文.pdf")

# SSRN Chinese paper
build_html("d:/aaaaa/民声币_学术论文_SSRN.md", "d:/aaaaa/民声币_学术论文_SSRN.html")
html_to_pdf("d:/aaaaa/民声币_学术论文_SSRN.html", "d:/aaaaa/民声币_学术论文_SSRN.pdf")
