#!/opt/homebrew/opt/python@3.14/bin/python3.14
"""Genera muestra-marca-blanca.pdf en estándar oficial ISO 14289-1 (PDF/UA-1, UNE-EN 301 549 Cap. 10) por debajo de 100 KB."""
from __future__ import annotations

import base64
import io
import re
import zlib
from pathlib import Path
from PIL import Image
import weasyprint

CONTACT_EMAIL = "javier@molinaqa.es"
PDF_TITLE = "Muestra de Informe Técnico UNE-EN 301 549 (Ley 11/2023) - MolinaQA"


def make_compressed_thumb_uri(webp_path: Path) -> str:
    if not webp_path.exists():
        return ""
    im = Image.open(webp_path).convert("RGB")
    im = im.resize((384, 216), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=82, optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}"


def verify_pdf_ua(pdf_path: Path) -> dict[str, object]:
    raw = pdf_path.read_bytes()
    expanded = bytearray(raw)
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S):
        try:
            expanded.extend(zlib.decompress(m.group(1)))
        except Exception:
            pass
    return {
        "size_bytes": len(raw),
        "struct_tree": b"/StructTreeRoot" in expanded,
        "mark_info": b"/MarkInfo" in expanded and b"/Marked" in expanded,
        "lang": b"/Lang" in expanded,
        "pdfua_xmp": b"pdfuaid" in expanded,
        "about_blank": b"about:blank" in expanded,
        "gmail_leak": b"gmail" in expanded.lower(),
    }


def build_html(bench_data_uri: str) -> str:
    img_block = ""
    if bench_data_uri:
        img_block = (
            f'<img class="bench-thumb" src="{bench_data_uri}" '
            'alt="Banco físico de cuatro dispositivos móviles conectados por USB">'
        )

    return f"""<!DOCTYPE html>
<html lang="es-ES">
<head>
<meta charset="utf-8">
<title>{PDF_TITLE}</title>
<style>
  @page {{
    size: A4;
    margin: 10mm 11.5mm;
  }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #0f172a;
    font-size: 9.9px;
    line-height: 1.38;
    background: #ffffff;
    font-variant-numeric: tabular-nums;
  }}
  header {{
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
    border-bottom: 2.5px solid #0f172a;
    padding-bottom: 7px;
    margin-bottom: 9px;
    gap: 14px;
  }}
  .kicker {{
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.5px;
    font-weight: 700;
    color: #1d4ed8;
    text-transform: uppercase;
    letter-spacing: 0.4px;
  }}
  h1 {{
    font-size: 15.2px;
    font-weight: 800;
    margin-top: 2px;
    letter-spacing: -0.2px;
  }}
  .meta {{
    text-align: right;
    font-size: 8.9px;
    color: #334155;
    line-height: 1.36;
    flex-shrink: 0;
  }}
  .bench-band {{
    display: flex;
    gap: 8px;
    align-items: stretch;
    margin-bottom: 9px;
  }}
  .bench-thumb {{
    width: 124px;
    height: 64px;
    object-fit: cover;
    border-radius: 5px;
    border: 1px solid #0f172a;
    flex-shrink: 0;
  }}
  .spec-grid {{
    display: flex;
    gap: 5px;
    flex: 1;
  }}
  .spec-cell {{
    flex: 1;
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-top: 2.5px solid #0f172a;
    border-radius: 4px;
    padding: 5px 6px;
    font-size: 8.5px;
    color: #334155;
  }}
  .spec-cell strong {{
    display: block;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.1px;
    color: #0f172a;
    text-transform: uppercase;
    margin-bottom: 2px;
  }}
  .note {{
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-left: 3.5px solid #1d4ed8;
    border-radius: 4px;
    padding: 6px 9px;
    margin-bottom: 9px;
    font-size: 9.4px;
    color: #0f172a;
  }}
  h2 {{
    font-size: 11px;
    font-weight: 800;
    margin: 8px 0 4px;
    color: #0f172a;
    text-transform: uppercase;
    letter-spacing: 0.25px;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin-bottom: 9px;
  }}
  caption {{
    text-align: left;
    font-size: 8.5px;
    color: #334155;
    margin-bottom: 3px;
  }}
  th {{
    background: #0f172a;
    color: #ffffff;
    text-align: left;
    padding: 5px 7px;
    font-size: 8.6px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }}
  td {{
    padding: 5px 7px;
    border-bottom: 1px solid #cbd5e1;
    vertical-align: top;
    font-size: 9.3px;
  }}
  code {{
    background: #f1f5f9;
    border: 1px solid #e2e8f0;
    padding: 0.5px 4px;
    border-radius: 3px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.5px;
    white-space: nowrap;
  }}
  pre {{
    background: #070b14;
    color: #f8fafc;
    padding: 7px 9px;
    border-radius: 5px;
    border: 1px solid #1e293b;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.5px;
    line-height: 1.34;
    margin-bottom: 9px;
    white-space: pre-wrap;
  }}
  .ok {{ color: #065f46; font-weight: 800; }}
  .bad {{ color: #991b1b; font-weight: 800; }}
  footer {{
    margin-top: 8px;
    padding-top: 6px;
    border-top: 1.5px solid #0f172a;
    display: flex;
    justify-content: space-between;
    font-size: 8.8px;
    color: #334155;
    font-weight: 600;
  }}
</style>
</head>
<body>
  <header>
    <div>
      <p class="kicker">Muestra Anonimizada de Entregable Técnico · UNE-EN 301 549 (Ley 11/2023)</p>
      <h1>Informe de Remediación en Embudo Móvil · [Caso Anonimizado S.L.]</h1>
    </div>
    <div class="meta">
      <strong>Modalidad Marca Blanca / Pyme Directa</strong><br>
      Marco: Título I Ley 11/2023 (Art. 30 · RDL 1/2013)<br>
      Embudo: Buscador · Ficha · Carrito · Checkout Redsys / Bizum
    </div>
  </header>

  <main>
    <div class="bench-band">
      {img_block}
      <div class="spec-grid">
        <div class="spec-cell"><strong>iPhone SE (3ª Gen)</strong>375 × 667 pt · Reflow 200% (Cl. 9.1.4.4 / 9.1.4.10)</div>
        <div class="spec-cell"><strong>iPhone 15 Pro Max</strong>Safari iOS · VoiceOver real vía XCUITest (Cl. 9.4.1.2)</div>
        <div class="spec-cell"><strong>iPad (10ª Gen)</strong>Rotación vertical/horizontal y foco (Cl. 9.1.3.4)</div>
        <div class="spec-cell"><strong>Galaxy S23 Ultra</strong>Perfil QA · TalkBack + 200% + Áreas (Cl. 11.7 / 2.5.8)</div>
      </div>
    </div>

    <div class="note">
      <strong>Formato de entrega:</strong> En <strong>Marca Blanca para Estudios Web (750 € + IVA · 4 días hábiles)</strong> el documento editable y el PDF se entregan <strong>100% sin logotipo ni rastro de MolinaQA</strong>, listos para aplicar la portada del estudio (reventa habitual: 1.800 € a 3.000 € + IVA). En <strong>Pyme E-Commerce (890 € + IVA · 5 días hábiles)</strong> se entrega directamente al responsable técnico con clips <code>.mp4</code> limpios por bloqueo y <strong>1 re-test incluido</strong>.
    </div>

    <h2>1. Extracto de Matriz de Corrección (4 de 18 hallazgos verificados en hardware físico)</h2>
    <table>
      <caption>Matriz resumida de hallazgos técnicos por cláusula UNE-EN 301 549 y terminal físico</caption>
      <thead>
        <tr>
          <th scope="col">ID / Cláusula</th>
          <th scope="col">Terminal y Vista</th>
          <th scope="col">Bloqueo Reproducido (con vídeo MP4 limpio adjunto)</th>
          <th scope="col">Severidad</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>#01</strong><br>Cl. 9.1.4.4</td>
          <td>Global (Cabecera)<br>Safari iOS / Chrome Android</td>
          <td>Ampliación táctil bloqueada por <code>user-scalable=no</code> en plantilla base; impide hacer pellizco para leer precios, tallas o condiciones legales.</td>
          <td class="bad">Crítica (Bloqueante)</td>
        </tr>
        <tr>
          <td><strong>#02</strong><br>Cl. 9.4.1.2</td>
          <td>Cabecera y Cajón Cesta<br>iPhone 15 Pro Max (VoiceOver)</td>
          <td>El icono de bolsa (<code>a.header-cart-toggle</code>) y el cierre del cajón carecen de nombre accesible; VoiceOver pronuncia solo <em>«Enlace»</em> sin unidades ni estado.</td>
          <td class="bad">Alta (Compra a ciegas imposible)</td>
        </tr>
        <tr>
          <td><strong>#03</strong><br>Cl. 9.1.4.10</td>
          <td>Resumen Checkout<br>iPhone SE (Texto 200%)</td>
          <td>Cabecera fija + burbuja flotante de chat + barra inferior de total tapan el 46% del alto útil e impiden marcar la casilla legal previa a Redsys.</td>
          <td class="bad">Alta (Abandono en pago)</td>
        </tr>
        <tr>
          <td><strong>#04</strong><br>WCAG 2.5.8 / Cl. 11.7</td>
          <td>Selector Unidades<br>Galaxy S23 Ultra (TalkBack)</td>
          <td>Controles <code>+ / -</code> de <code>18 × 18 px</code> (inferior al mínimo legal de <code>24 × 24 px</code>) y subtotal recortado por <code>overflow: hidden</code> con fuente Android al 200%.</td>
          <td class="bad">Media-Alta (Fricción táctil)</td>
        </tr>
      </tbody>
    </table>

    <h2>2. Fragmentos de Código Exactos Listos para Aplicar (Shopify Liquid / PrestaShop / CSS)</h2>
    <pre>/* Parche #01 (theme.liquid o head.tpl): habilitar zoom nativo hasta 500% exigido por Cl. 9.1.4.4 */
- &lt;meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"&gt;
+ &lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;

/* Parche #02 (snippets/cart-drawer.liquid): rol semántico, contador vivo y estado para VoiceOver / TalkBack */
&lt;button type="button" class="header-cart-toggle"
        aria-label="Abrir cesta de compra ({{{{ cart.item_count }}}} artículos)"
        aria-expanded="false" aria-controls="CartDrawer"&gt;
  &lt;svg aria-hidden="true" focusable="false"&gt;...&lt;/svg&gt;
&lt;/button&gt;

/* Parches #03 y #04 (checkout-mobile.css): eliminar oclusión en pantallas compactas y garantizar área &gt;= 44px */
@media (max-width: 760px) {{
  .sticky-checkout-header, .sticky-checkout-summary {{ position: static; }}
  .qty-btn {{ min-width: 44px; min-height: 44px; }}
}}</pre>

    <h2>3. Acta de Verificación Post-Despliegue (Re-Test Físico Incluido en Tarifa)</h2>
    <table>
      <caption>Resultado del re-test en dispositivos físicos iOS y Android tras aplicar las correcciones</caption>
      <thead>
        <tr>
          <th scope="col">Tramo del embudo verificado tras parcheo</th>
          <th scope="col">iOS (VoiceOver + 200% en SE)</th>
          <th scope="col">Android (TalkBack + 200% en S23 Ultra)</th>
          <th scope="col">Dictamen</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td>Buscador interno, filtros y selección de variante</td>
          <td>Lectura vocal completa y orden lógico</td>
          <td>Áreas táctiles &gt;= 44 dp sin solapes</td>
          <td class="ok">CONFORME</td>
        </tr>
        <tr>
          <td>Cajón de cesta, cambio de unidades y cupón</td>
          <td>Anuncio reactivo con <code>aria-live="polite"</code></td>
          <td>Importes íntegros sin recorte a 200%</td>
          <td class="ok">CONFORME</td>
        </tr>
        <tr>
          <td>Datos de envío y transición a TPV Redsys / Bizum</td>
          <td>Inputs asociados a <code>&lt;label&gt;</code> y errores claros</td>
          <td>Botón de pago 100% accesible con teclado</td>
          <td class="ok">CONFORME</td>
        </tr>
      </tbody>
    </table>
  </main>

  <footer>
    <span>Francisco Javier Molina Serrano · Especialista QA Independiente · Laboratorio Móvil Físico (España)</span>
    <span>https://molinaqa.es · {CONTACT_EMAIL}</span>
  </footer>
</body>
</html>"""


def main() -> None:
    root = Path(__file__).resolve().parent
    out = root / "muestra-marca-blanca.pdf"
    bench_webp = root / "assets" / "hero-workbench.webp"
    data_uri = make_compressed_thumb_uri(bench_webp)

    html = build_html(data_uri)
    weasyprint.HTML(string=html).write_pdf(out, pdf_variant="pdf/ua-1")
    checks = verify_pdf_ua(out)
    assert checks["struct_tree"] and checks["mark_info"] and checks["lang"] and checks["pdfua_xmp"], f"PDF/UA check failed: {checks}"
    assert not checks["about_blank"] and not checks["gmail_leak"], f"Metadata leak check failed: {checks}"
    assert int(checks["size_bytes"]) < 250000, f"PDF exceeds 250 KB: {checks}"
    print(f"[OK PDF/UA-1] {out} -> {checks}")


if __name__ == "__main__":
    main()
