# MAPA DE SUPERFICIES · CANÓNICAS VS. HISTÓRICAS (2027-01-02)
**Decisión T3 pendiente para borrados: ninguna superficie se ha eliminado.**

| Superficie | Rol | Estado | Acción recomendada |
|---|---|---|---|
| `index.html` + `hero.css` + `hero.js` | **Canónica** · producto MentorAI Windows (landing v3.1 M3 Expressive) | VERIFICADO (HTTP 200 + sha256 en preview local) | Conservar y promover (T3) |
| `PROMPTS_EXPANSION_MAXIMA/INDEX.html` | **Canónica** · Control Room v3.1 (407 entradas / 402 prompts v3) | VERIFICADO (HTTP 200 + sha256 en preview local) | Conservar y promover (T3) |
| `PROMPTS_EXPANSION_MAXIMA/` (fichas .md, contrato, evidencias, grafo, inventario) | **Canónica** · biblioteca y verdad operativa | VERIFICADO (0 secretos, 29/29 puertas web) | Conservar |
| `docs.html`, `accesibilidad.html`, `accesibilidad` ES/EN, `privacidad.html`, `aviso-legal.html`, `404.html` | Complementarias de producto | NO VERIFICADO (estilo no elevado) | Alinear estilos en T1 posterior |
| `producto/landing.html` | Histórica · landing alternativa | `canonical → index.html` + `noindex` añadidos | Consolidar/retirar (T3) |
| `site/index.html` | Histórica · prototipo con shader antiguo y copia desactualizada | `canonical → index.html` + `noindex` añadidos | Consolidar/retirar (T3) |
| `plataforma/PROTOTIPO.html` | Histórica · prototipo de diseño | `canonical → index.html` + `noindex` añadidos | Conservar solo como referencia interna |

**Regla aplicada:** en lugar de borrar versiones solapadas sin aprobación (T3), se han marcado `canonical` + `noindex` para evitar la indexación duplicada y se documenta la decisión. El borrado efectivo requiere aprobación humana.
