#!/opt/homebrew/opt/python@3.14/bin/python3.14
"""Genera muestra-marca-blanca.pdf (ejemplo técnico anonimizado de entregable real para pymes y estudios web)."""
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; color: #0f172a; font-size: 11px; line-height: 1.45; }
  .top { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #0f172a; padding-bottom: 8px; margin-bottom: 12px; }
  .kicker { font-size: 9.5px; font-weight: 700; color: #1e40af; text-transform: uppercase; letter-spacing: 0.5px; }
  h1 { font-size: 17px; font-weight: 800; margin-top: 2px; }
  .meta { text-align: right; font-size: 9.8px; color: #475569; }
  .note { background: #eff6ff; border-left: 3.5px solid #1e40af; padding: 8px 10px; margin-bottom: 12px; font-size: 10.4px; }
  h2 { font-size: 12.5px; font-weight: 800; margin: 10px 0 6px; color: #0f172a; }
  table { width: 100%; border-collapse: collapse; margin-bottom: 12px; }
  th { background: #0f172a; color: #fff; text-align: left; padding: 6px 7px; font-size: 9.6px; text-transform: uppercase; }
  td { padding: 7px; border-bottom: 1px solid #cbd5e1; vertical-align: top; font-size: 10.3px; }
  code { background: #f1f5f9; padding: 1px 4px; border-radius: 3px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 9.5px; }
  pre { background: #0f172a; color: #f8fafc; padding: 8px 10px; border-radius: 5px; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 9.4px; line-height: 1.38; margin-bottom: 10px; white-space: pre-wrap; }
  .ok { color: #166534; font-weight: 700; }
  .bad { color: #991b1b; font-weight: 700; }
  .footer { margin-top: 14px; padding-top: 7px; border-top: 1px solid #cbd5e1; display: flex; justify-content: space-between; font-size: 9.6px; color: #475569; font-weight: 600; }
</style>
</head>
<body>
  <div class="top">
    <div>
      <div class="kicker">Muestra Anonimizada de Entregable Técnico · UNE-EN 301 549 (Ley 11/2023)</div>
      <h1>Informe de Remediación en Embudo Móvil · [Tienda Cliente S.L.]</h1>
    </div>
    <div class="meta">
      Versión Marca Blanca / Directa<br>
      Terminales usados: iPhone SE (iOS) + Galaxy S23 Ultra (Android)<br>
      Alcance: Buscador → Ficha → Carrito → Checkout Redsys
    </div>
  </div>

  <div class="note">
    <strong>Nota sobre esta muestra:</strong> En los encargos en <strong>Marca Blanca (750 € + IVA)</strong> este documento se entrega en formato editable y PDF limpio sin ningún rastro ni logotipo mío, listo para que el estudio web ponga su portada corporativa. En encargos directos de <strong>Pyme E-Commerce (890 € + IVA)</strong> se entrega directamente al responsable técnico o agencia mantenedora con los vídeos <code>.mp4</code> adjuntos.
  </div>

  <h2>Extracto de Matriz de Corrección Directa (3 de 18 puntos verificados en hardware real)</h2>
  <table>
    <thead>
      <tr>
        <th>ID / Cláusula</th>
        <th>Pantalla y Terminal</th>
        <th>Fallo Reproducido (con clip MP4 adjunto)</th>
        <th>Prioridad</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>#01</strong><br>Cl. 9.1.4.4</td>
        <td>Global (Cabecera)<br>Safari iOS / Chrome Android</td>
        <td>Pellizco táctil bloqueado por directiva <code>user-scalable=no</code> en plantilla principal; impide ampliar precios e ingredientes a clientes con baja visión.</td>
        <td class="bad">Crítica (Bloqueante)</td>
      </tr>
      <tr>
        <td><strong>#02</strong><br>Cl. 9.4.1.2</td>
        <td>Cabecera y Drawer Cesta<br>VoiceOver iPhone 15 Pro Max</td>
        <td>El icono de bolsa (<code>a.header-cart-toggle</code>) y el aspa de cierre del carrito carecen de etiqueta accesible; VoiceOver lee solo <em>«Enlace»</em> sin indicar unidades ni acción.</td>
        <td class="bad">Alta (Compra a ciegas imposible)</td>
      </tr>
      <tr>
        <td><strong>#03</strong><br>Cl. 9.1.4.10</td>
        <td>Resumen Checkout<br>iPhone SE (Texto 200%)</td>
        <td>La barra inferior fija de WhatsApp + barra sticky de total tapan el 46% de la pantalla a 200% de letra e impiden pulsar la casilla de condiciones antes de pagar.</td>
        <td class="bad">Alta (Abandono en pago)</td>
      </tr>
    </tbody>
  </table>

  <h2>Ejemplo de Hoja de Código Lista para Copiar por el Desarrollador (Shopify / PrestaShop / WooCommerce)</h2>
  <pre>/* Corrección #01 (sections/header.liquid o head.tpl): permitir ampliación táctil hasta 500% */
- &lt;meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=no"&gt;
+ &lt;meta name="viewport" content="width=device-width, initial-scale=1"&gt;

/* Corrección #02 (snippets/cart-drawer.liquid): anunciar acción y contador real a VoiceOver / TalkBack */
&lt;button type="button" class="header-cart-toggle"
        aria-label="Abrir carrito de compra ({{ cart.item_count }} artículos)"
        aria-expanded="false" aria-controls="CartDrawer"&gt;
  &lt;svg aria-hidden="true" focusable="false"&gt;...&lt;/svg&gt;
&lt;/button&gt;

/* Corrección #03 (checkout-mobile.css): liberar altura útil cuando el usuario usa fuente grande / zoom */
@media (max-width: 480px) and (max-height: 700px) {
  .whatsapp-floating-bubble { bottom: 76px; transform: scale(0.85); }
  .sticky-checkout-bar { position: static; }
}</pre>

  <h2>Resumen de Verificación Post-Despliegue (Re-Test Incluido en Tarifa)</h2>
  <table>
    <thead>
      <tr>
        <th>Flujo comprobado tras parcheo</th>
        <th>iOS VoiceOver + 200%</th>
        <th>Android TalkBack + 200%</th>
        <th>Estado</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Búsqueda de producto y filtro por talla</td>
        <td>Anuncio vocal completo y sin solapes</td>
        <td>Foco lineal correcto (48×48 dp)</td>
        <td class="ok">CONFORME</td>
      </tr>
      <tr>
        <td>Añadir a cesta, modificar unidades y cupón</td>
        <td>Contador anunciado vía <code>aria-live="polite"</code></td>
        <td>Lectura clara de subtotal e impuestos</td>
        <td class="ok">CONFORME</td>
      </tr>
      <tr>
        <td>Formulario de envío y salto a TPV Redsys / Bizum</td>
        <td>Etiquetas <code>&lt;label&gt;</code> asociadas + errores claros</td>
        <td>Botón de pago 100% visible con teclado abierto</td>
        <td class="ok">CONFORME</td>
      </tr>
    </tbody>
  </table>

  <div class="footer">
    <span>Francisco Javier Molina Serrano · Laboratorio QA Móvil Independiente</span>
    <span>molinaqa.es · frankmolinaser@gmail.com</span>
  </div>
</body>
</html>"""

def main() -> None:
    out = Path(__file__).resolve().parent / "muestra-marca-blanca.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch(channel="chrome", headless=True)
        page = b.new_page()
        page.set_content(HTML, wait_until="load")
        page.pdf(path=str(out), format="A4", print_background=True, margin={"top": "12mm", "right": "13mm", "bottom": "12mm", "left": "13mm"})
        b.close()
    print(f"[OK] {out}")

if __name__ == "__main__":
    main()
