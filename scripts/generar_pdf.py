"""Genera el PDF de entrega del Grupo 11 en local, sin LaTeX.

    notebook --(nbconvert)--> HTML --(Chrome headless)--> PDF --(pypdf)--> uno solo

Requisitos: Google Chrome, pypdf y un entorno con nbconvert. Para crearlo:
    conda create -y -n pdf_grupo11 python=3.11 nbconvert
y para borrarlo cuando ya no haga falta:
    conda env remove -n pdf_grupo11

Alternativa en Colab: notebooks/04_generar_pdf.ipynb
"""
import subprocess, pathlib, re, html, sys, shutil

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TRABAJO = pathlib.Path("/tmp/pdfs_g11"); TRABAJO.mkdir(exist_ok=True)
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CONDA = ["conda", "run", "-n", "pdf_grupo11"]

NOTEBOOKS = [
    ("03_memoria_final",         "Memoria del proyecto"),
    ("01_estrategia1_scratch",   "Estrategia 1 - CNN secuencial"),
    ("01b_estrategia1_residual", "Estrategia 1 - CNN residual"),
    ("01c_gradcam",              "Aportacion creativa - Grad-CAM"),
    ("02_estrategia2_transfer",  "Estrategia 2 - redes pre-entrenadas"),
]

IMPRESION = """
<style>
  /* Las líneas largas de código se cortaban por la derecha al imprimir */
  pre, code, .highlight pre, .jp-OutputArea-output pre, div.output_area pre {
      white-space: pre-wrap !important;
      word-break: break-word !important;
      overflow-wrap: anywhere !important;
      font-size: 8.5pt !important;
  }
  .jp-Cell, .jp-OutputArea-child, div.cell, img { page-break-inside: avoid; }
  img, svg { max-width: 100% !important; height: auto !important; }

  /* Las tablas anchas (Styler de pandas) se quedaban dentro de un contenedor con
     scroll lateral, así que al imprimir se cortaba la última columna. Se quita el
     scroll y se encoge la tabla lo justo para que quepa entera. */
  .jp-OutputArea-output, .jp-OutputArea-child, .jp-RenderedHTMLCommon,
  div.output_subarea, div.output_area, div.output_html {
      overflow: visible !important;
      overflow-x: visible !important;
      max-width: 100% !important;
      width: auto !important;
  }
  /* Solo las tablas de salida se encogen; las escritas en markdown se dejan como están. */
  .jp-OutputArea-output table, div.output_area table, div.output_html table, table.dataframe {
      font-size: 7.2pt !important;
      border-collapse: collapse !important;
      max-width: 100% !important;
      width: auto !important;
      table-layout: auto !important;
  }
  .jp-OutputArea-output table th, .jp-OutputArea-output table td,
  div.output_area table th, div.output_area table td,
  table.dataframe th, table.dataframe td {
      padding: 1.5px 4px !important;
      line-height: 1.25 !important;
  }

  body { -webkit-print-color-adjust: exact; }
  @page { margin: 1.4cm; }
</style>
"""


def ajustar_para_imprimir(html_path):
    """Inyecta estilos de impresión en el HTML que genera nbconvert."""
    t = html_path.read_text(encoding="utf-8")
    if IMPRESION in t:
        return
    t = t.replace("</head>", IMPRESION + "</head>", 1) if "</head>" in t else IMPRESION + t
    html_path.write_text(t, encoding="utf-8")


def a_pdf(html_path, pdf_path):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", f"file://{html_path}"],
                   capture_output=True, text=True)
    return pdf_path.exists()

# ---------- notebooks ----------
piezas = []
for nombre, titulo in NOTEBOOKS:
    origen = RAIZ / "notebooks" / f"{nombre}.ipynb"
    r = subprocess.run(CONDA + ["jupyter", "nbconvert", "--to", "html",
                                "--output-dir", str(TRABAJO), str(origen)],
                       capture_output=True, text=True)
    h, p = TRABAJO / f"{nombre}.html", TRABAJO / f"{nombre}.pdf"
    if h.exists():
        ajustar_para_imprimir(h)
    if h.exists() and a_pdf(h, p):
        print(f"OK  {titulo:<40} {p.stat().st_size//1024:>5} KB")
        piezas.append((p, titulo))
    else:
        print(f"FALLO {titulo}: {r.stderr.strip().splitlines()[-1][:120] if r.stderr else '?'}")

# ---------- anexos en markdown ----------
def md_a_html(md_path, destino):
    src = md_path.read_text(encoding="utf-8")
    def inline(t):
        t = html.escape(t)
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", t)
        t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"<a href='\2'>\1</a>", t)
        return t
    out, lista, item, tabla = [], False, False, False
    for l in src.split("\n"):
        l = l.rstrip()
        if not l.strip():
            continue
        if l.startswith("|"):
            celdas = [c.strip() for c in l.strip("|").split("|")]
            if set("".join(celdas)) <= set("-: "):
                continue
            if not tabla:
                out.append("<table>"); tabla = True
            out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in celdas) + "</tr>")
            continue
        if tabla:
            out.append("</table>"); tabla = False
        num = re.match(r"^(\d+)\.\s+(.*)$", l)
        if l.startswith("####"):
            if item: out.append("</li>"); item = False
            if lista: out.append("</ol>"); lista = False
            out.append(f"<h4>{inline(l[5:])}</h4>")
        elif l.startswith("### "): out.append(f"<h3>{inline(l[4:])}</h3>")
        elif l.startswith("## "):  out.append(f"<h2>{inline(l[3:])}</h2>")
        elif l.startswith("# "):   out.append(f"<h1>{inline(l[2:])}</h1>")
        elif l.startswith("---"):
            if item: out.append("</li>"); item = False
            if lista: out.append("</ol>"); lista = False
            out.append("<hr>")
        elif l.startswith("> "):   out.append(f"<blockquote>{inline(l[2:])}</blockquote>")
        elif l.startswith("- "):
            if item: out.append("</li>"); item = False
            if lista: out.append("</ol>"); lista = False
            out.append(f"<p class='obs'>{inline(l[2:])}</p>")
        elif num:
            if item: out.append("</li>")
            if not lista: out.append("<ol>"); lista = True
            out.append(f"<li value='{num.group(1)}'>{inline(num.group(2))}")
            item = True
        elif l.strip().startswith("*Finalidad:*"):
            out.append(f"<div class='fin'>{inline(l.strip())}</div>")
        else: out.append(f"<p>{inline(l)}</p>")
    if item: out.append("</li>")
    if lista: out.append("</ol>")
    if tabla: out.append("</table>")
    estilo = """<style>@page{margin:2cm}
      body{font-family:Georgia,serif;font-size:10.5pt;line-height:1.45;color:#1a1a1a;max-width:17cm;margin:1.5cm auto}
      h1{font-size:17pt}h2{font-size:15pt;margin:0 0 .3em}h3{font-size:12pt;margin:.6em 0 .2em}
      h4{font-size:11.5pt;margin:1.4em 0 .5em;border-bottom:1px solid #ccc;padding-bottom:.2em;page-break-after:avoid}
      p{margin:.35em 0}ol{padding-left:1.6em}li{margin:.5em 0;page-break-inside:avoid}
      .fin{font-size:9.5pt;color:#444;margin-top:.1em}.obs{text-align:justify;margin:.4em 0}
      blockquote{margin:.8em 0;padding:.6em .9em;border-left:3px solid #999;background:#f6f6f6;font-size:9.5pt}
      code{font-family:Menlo,monospace;font-size:9pt;background:#f0f0f0;padding:.05em .3em;border-radius:3px}
      table{border-collapse:collapse;margin:.6em 0;font-size:9.5pt}td{border:1px solid #ccc;padding:.25em .5em}
      hr{border:0;border-top:1px solid #ddd;margin:1.2em 0}a{color:#1a1a1a}</style>"""
    destino.write_text(f"<!doctype html><html lang='es'><head><meta charset='utf-8'>{estilo}</head><body>"
                       + "\n".join(out) + "</body></html>", encoding="utf-8")

anexos = []
for md in sorted((RAIZ / "anexos").glob("*.md")):
    h = TRABAJO / (md.stem + ".html"); p = TRABAJO / (md.stem + ".pdf")
    md_a_html(md, h)
    if a_pdf(h, p):
        print(f"OK  anexo: {md.stem[:44]:<40} {p.stat().st_size//1024:>5} KB")
        anexos.append(p)

# ---------- unir ----------
from pypdf import PdfWriter, PdfReader
FINAL = RAIZ / "07MIAR_Proyecto_Grupo11.pdf"
if not piezas:
    sys.exit("no se generó ningún PDF")

esc, indice = PdfWriter(), []
for pdf, titulo in piezas:
    ini = len(esc.pages)
    for pag in PdfReader(str(pdf)).pages: esc.add_page(pag)
    esc.add_outline_item(titulo, ini)
    indice.append((titulo, ini + 1, len(esc.pages)))
if anexos:
    ini_anexos = len(esc.pages)
    padre = esc.add_outline_item("Anexo - Prompts de IA utilizados", ini_anexos)
    for pdf in anexos:
        ini = len(esc.pages)
        for pag in PdfReader(str(pdf)).pages: esc.add_page(pag)
        esc.add_outline_item(pdf.stem[:60], ini, parent=padre)
    indice.append(("Anexo - Prompts de IA utilizados", ini_anexos + 1, len(esc.pages)))

with open(FINAL, "wb") as f: esc.write(f)
print(f"\n{FINAL.name}: {len(esc.pages)} páginas, {FINAL.stat().st_size//1024} KB\n")
print(f"{'Contenido':<42}{'desde':>7}{'hasta':>7}")
for t, a, b in indice: print(f"{t:<42}{a:>7}{b:>7}")
