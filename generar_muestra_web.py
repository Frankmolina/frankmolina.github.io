#!/opt/homebrew/opt/python@3.14/bin/python3.14
"""Genera muestra-marca-blanca.pdf (ejemplo técnico 100% anonimizado de 1 página A4 con fotografía real del banco de pruebas)."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

# EMAIL_CONTACTO: sustituir frankmolinaser@gmail.com por javier@molinaqa.es cuando esté activo
CONTACT_EMAIL = "frankmolinaser@gmail.com"


def build_html(bench_data_uri: str) -> str:
    img_block = ""
    if bench_data_uri:
        img_block = f'<img class="bench-thumb" src="{bench_data_uri}" alt="Banco físico de 4 dispositivos">'

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #0f172a;
    font-size: 10.1px;
    line-height: 1.4;
    background: #ffffff;
    font-variant-numeric: tabular-nums;
  }}
  .top {{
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
    font-size: 8.6px;
    font-weight: 700;
    color: #1d4ed8;
    text-transform: uppercase;
    letter-spacing: 0.4px;
  }}
  h1 {{
    font-size: 15.6px;
    font-weight: 800;
    margin-top: 2px;
    letter-spacing: -0.2px;
  }}
  .meta {{
    text-align: right;
    font-size: 9px;
    color: #334155;
    line-height: 1.36;
    flex-shrink: 0;
  }}
  .bench-band {{
    display: grid;
    grid-template-columns: 128px 1fr;
    gap: 8px;
    align-items: stretch;
    margin-bottom: 9px;
  }}
  .bench-thumb {{
    width: 128px;
    height: 100%;
    max-height: 66px;
    object-fit: cover;
    border-radius: 5px;
    border: 1px solid #0f172a;
    display: block;
  }}
  .spec-grid {{
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 5px;
  }}
  .spec-cell {{
    background: #f8fafc;
    border: 1px solid #cbd5e1;
    border-top: 2.5px solid #0f172a;
    border-radius: 4px;
    padding: 5px 6px;
    font-size: 8.7px;
    color: #334155;
  }}
  .spec-cell strong {{
    display: block;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.2px;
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
    font-size: 9.5px;
    color: #0f172a;
  }}
  h2 {{
    font-size: 11.2px;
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
  th {{
    background: #0f172a;
    color: #ffffff;
    text-align: left;
    padding: 5px 7px;
    font-size: 8.7px;
    text-transform: uppercase;
    letter-spacing: 0.3px;
  }}
  td {{
    padding: 5.5px 7px;
    border-bottom: 1px solid #cbd5e1;
    vertical-align: top;
    font-size: 9.5px;
  }}
  code {{
    background: #f1f5f9;
    border: 1px solid #e2e8f0;
    padding: 0.5px 4px;
    border-radius: 3px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.7px;
  }}
  pre {{
    background: #070b14;
    color: #f8fafc;
    padding: 7.5px 9.5px;
    border-radius: 5px;
    border: 1px solid #1e293b;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 8.7px;
    line-height: 1.35;
    margin-bottom: 9px;
    white-space: pre-wrap;
  }}
  .ok {{ color: #065f46; font-weight: 800; }}
  .bad {{ color: #991b1b; font-weight: 800; }}
  .footer {{
    margin-top: 8px;
    padding-top: 6px;
    border-top: 1.5px solid #0f172a;
    display: flex;
    justify-content: space-between;
    font-size: 8.9px;
    color: #334155;
    font-weight: 600;
  }}
</style>
</head>
<body>
  <div class="top">
    <div>
      <div class="kicker">Muestra Anonimizada de Entregable Técnico · UNE-EN 301 549 (Ley 11/2023)</div>
      <h1>Informe de Remediación en Embudo Móvil · [Caso Anonimizado S.L.]</h1>
    </div>
    <div class="meta">
      <strong>Modalidad Marca Blanca / Pyme Directa</strong><br>
      Marco: Título I Ley 11/2023 (Art. 30 · RDL 1/2013)<br>
      Embudo: Buscador · Ficha · Carrito · Checkout Redsys / Bizum
    </div>
  </div>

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
    <thead>
      <tr>
        <th>ID / Cláusula</th>
        <th>Terminal y Vista</th>
        <th>Bloqueo Reproducido (con vídeo MP4 limpio adjunto)</th>
        <th>Severidad</th>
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
    <thead>
      <tr>
        <th>Tramo del embudo verificado tras parcheo</th>
        <th>iOS (VoiceOver + 200% en SE)</th>
        <th>Android (TalkBack + 200% en S23 Ultra)</th>
        <th>Dictamen</th>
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
        <td>Anuncio reactivo vía <code>aria-live="polite"</code></td>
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

  <div class="footer">
    <span>Francisco Javier Molina Serrano · Especialista QA Independiente · Laboratorio Móvil Físico (España)</span>
    <span>https://molinaqa.es · {CONTACT_EMAIL}</span>
  </div>
</body>
</html>"""


def main() -> None:
    root = Path(__file__).resolve().parent
    out = root / "muestra-marca-blanca.pdf"
    bench_webp = root / "assets" / "hero-workbench.webp"
    data_uri = ""
    if bench_webp.exists():
        b64 = base64.b64encode(bench_webp.read_bytes()).decode("ascii")
        data_uri = f"data:image/webp;base64,{b64}"

    html = build_html(data_uri)
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        page = b.new_page()
        page.set_content(html, wait_until="load")
        page.pdf(
            path=str(out),
            format="A4",
            print_background=True,
            margin={"top": "10.5mm", "right": "12mm", "bottom": "10.5mm", "left": "12mm"},
        )
        b.close()
    print(f"[OK] {out}")


if __name__ == "__main__":
    main()
