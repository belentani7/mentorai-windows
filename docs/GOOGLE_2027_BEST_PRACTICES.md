# GOOGLE 2027 BEST PRACTICES · APLICACIÓN VERIFICADA
**Corte 2027-01-02 · Superficies: `PROMPTS_EXPANSION_MAXIMA/INDEX.html` (v3.1) · `index.html` + `hero.css`**

## 1. Material 3 Expressive (Google, 46 estudios / >18.000 participantes)
| Principio | Aplicación concreta |
|---|---|
| Color expresivo + tonal surfaces | Escala `--s0..--s4` derivada del CANON (`#05030a`, `#ff073a`, `#d4af37`, `#4de8e0`); profundidad por tono, no por sombras apiladas |
| Forma y *containment* | Squircle 14/22/32 px y píldora; variación controlada de radii (`.card:nth-child(even)`), sin rejilla de tarjetas idénticas |
| Tamaño y jerarquía | Tipografía enfatizada (`clamp`, `letter-spacing` negativo, `text-wrap: balance`), 48 px de objetivo táctil (Google recomienda ≥48×48dp, más estricto que WCAG 2.2 24×24 CSS px) |
| Movimiento con física de muelle | `--spring: cubic-bezier(.2,1.32,.34,1)` para desplazamiento; `--effects` para color/opacidad; animación ligada a acción y estado, nunca decorativa |
| 3 niveles de contraste | Estándar / medio / alto con conmutador persistente `data-contrast="high"`; texto ≥4,5:1 y elementos gráficos ≥3:1 |
| *Respect core journeys* | **Nunca se eliminan etiquetas de texto** (hallazgo de usabilidad de Google); navegación y búsqueda explícitas, command palette `Ctrl+K` |
| Nota de plataforma | La documentación oficial advierte que **M3 Expressive no está implementado en `@material/web`** (mantenimiento) ⇒ implementación CSS spec-aligned sin dependencias externas |

## 2. Core Web Vitals 2027 (umbrales Google, p75 real)
| Métrica | Umbral | Medidas aplicadas | Estado local |
|---|---|---|---|
| LCP | ≤2,5 s | HTML estático, sin CDN/fuentes externas, JSON embebido compacto (6,6 MB → 4,6 MB, −28 %), sin cadena de scripts bloqueantes | **Medición de campo: NO VERIFICADO** |
| INP | ≤200 ms | Vanilla JS, renderizado por `DocumentFragment` en lotes de 60, `textContent` en lugar de `innerHTML` para prompt completo, sin `eval`, sin tags de terceros | **Medición de campo: NO VERIFICADO** |
| CLS | ≤0,1 | `min-height`/`contain-intrinsic-size` reservados en tarjetas, sin inserciones sobre el contenido en lectura, sin fuentes web con swap | **Medición de campo: NO VERIFICADO** |

Nota 2027: Chrome incluye *soft navigations* en los datos de campo desde mayo 2027; la arquitectura de página estática sin enrutado SPA evita ese riesgo.

## 3. Accesibilidad (WCAG 2.2 AA · EN 301 549 cl.9 vigente · EAA)
- **2.4.11 Focus not obscured:** `scroll-padding-top: 96px` y barra fija translúcida debajo del foco.
- **2.5.8 Target size:** todos los botones/enlaces interactivos ≥48 px (M3), por encima del mínimo WCAG.
- **2.5.7 Dragging:** sin interacciones por arrastre; alternativa de teclado completa (`/`, `Ctrl+K`, `Esc`, `Enter`).
- Contraste alto conmutable, `skip-link`, landmarks semánticos, `aria-pressed`, `aria-live="polite"` en el contador, `prefers-reduced-motion` con anulación total.
- Sin gradientes de texto, sin barras de acento lateral, sin iconos como sustituto de etiquetas.

## 4. Seguridad y Cadena de Suministro (coherente con v3)
- Sin dependencias npm/CDN en las superficies estáticas; cero scripts de terceros.
- Cabeceras `X-Content-Type-Options`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy` y CSP en `vercel.json` y en el servidor de preview.
- Datos embebidos como `<script type="application/json">` (no ejecutable), escape HTML de todo texto dinámico (`esc()`), 0 secretos reales y 0 caracteres CJK/cirílico/árabe.
- Contenido de Drive/README/issues tratado como **dato no confiable** (OWASP LLM01); API de Vercel sin falsear `framework` ni `buildCommand` no-op.

## 5. IA y contenido (Google Search / AI features 2026-2027)
- Sin archivos `llms.txt` ni marcado especial inventado: contenido real en HTML textual, encabezados descriptivos, metadatos y JSON-LD coherente con la página visible (`CollectionPage`, `numberOfItems: 407`).
- Prohibidos los claims no verificables («nivel Harvard»); el estado de cada despliegue figura como VERIFICADO / NO VERIFICADO / BLOQUEADO.

## 6. Brechas abiertas (no disfrazadas)
- Lighthouse móvil real y datos CrUX: **NO VERIFICADOS** en este sandbox (sin navegador/field data).
- Despliegues Vercel externos: **NO VERIFICADOS** por HTTP (egress restringido) y con rotación de `vcp_` pendiente (T3).
- El `hero.js` original conserva WebGL propio con pausa fuera de pantalla; su presupuesto de FPS en Intel UHD 620 sigue **NO VERIFICADO**.
