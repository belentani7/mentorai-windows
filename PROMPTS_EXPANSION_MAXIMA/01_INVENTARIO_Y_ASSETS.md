# ÍNDICE DE EVIDENCIA v3 · PROMPTS DE AMPLIACIÓN MÁXIMA
**Corte 2027-01-02 · Ecosistema belentani7 · Google Drive + GitHub**

## Reconciliación de inventario (v3 §0 / §2)
| Conteo | Origen | Fecha | Estado |
|---|---|---|---|
| 487 | Hoja de triage histórica (430 privados / 57 públicos / 113 archivados) | 2026-10-16 | **HISTÓRICO** |
| 383 | `FLOTA · 383 repositorios clasificados` (311+13 privados, 59 públicos) | 2026-12-31 | **HISTÓRICO** |
| ~115 | Búsqueda parcial de sesión anterior | sesión previa | **HISTÓRICO** (sin query/paginación) |
| 60 | GitHub API autenticada, `gh repo list belentani7 --limit 100` (públicos) | 2027-01-02 | **VERIFICADO (API)** |
| **384** | **Unión deduplicada: 324 privados (censo) + 60 públicos (API), incl. `noiacore-site`** | **2027-01-02** | **CANÓNICO PARA ESTE DOSSIER** |

**Límite de verdad:** el número canónico de la cuenta completa (incluidos privados no accesibles con los tokens actuales) **no está verificado** por inventario autenticado paginado hasta el final ⇒ `UNVERIFIED` (ver `SEGURIDAD_Y_ROTACION.md` paso 5). Los 16 despliegues creados en sesiones previas figuran como `UNVERIFIED`: no se reportan como ✅ ni se les asigna `readyState` sin HTTP 200 + sha256 + captura + timestamp.

## Alcance verificado
| Fuente | Registros | Método |
|---|---:|---|
| GitHub API autenticada (`belentani7`) | 60 públicos | Árbol Git completo, README, licencia, CI, tests, URLs |
| Censo `FLOTA · 383 repositorios clasificados` (Drive) | 383 (59 públicos + 324 privados) | Metadatos: grupo, visibilidad, licencia, lenguaje, MB, push, URL, descripción |
| Repo nuevo tras el censo | 1 (`noiacore-site`) | API 2027-01-02 |
| **Total repositorios únicos** | **384** | Unión deduplicada |
| Proyectos/entregas exclusivos de Drive | 18 | Carpetas, documentos, ZIP, capturas y manifiestos observados |
| **Total prompts individuales v3** | **402** | + 1 maestro v3 + v3 íntegro + v3 compacto + contrato + incidente = **407 entradas en `INDEX.html`** |

## Distribución del censo (383)
| Grupo | Repos |
|---|---:|
| 01 COMERCIAL Catamaran | 8 |
| 02 EDUCATIVA | 21 |
| 03 JUDAS OMEGA NOIACORE | 43 |
| 04 JAVA | 3 |
| 05 PLATAFORMA Y HERRAMIENTAS | 138 |
| 06 RESTO | 147 |
| 90 PERSONAL NO DESPLEGAR | 23 |

## Incidente de credenciales (BLOQUEADO · T3, sin valores)
Ver `SEGURIDAD_Y_ROTACION.md`: los tokens hallados en «Sit letra», «Porta porta» y «Porta» se tratan como **comprometidos**; copias temporales destruidas; rotación/revocación = acción humana T3.

## Separación de credenciales (sin valores)
Se localizaron credenciales en Drive en los documentos «Sit letra», «Porta porta» y «Porta» (tokens de GitHub y Vercel) y la carpeta `CREDENCIAL_GCP_CIFRADA_PRIVADA_2026-11-17`. Se usaron **únicamente en memoria para verificar identidad y alcance autenticado**, se movieron fuera del checkout y **no aparecen en ningún prompt, índice ni archivo del repositorio**. Los tokens no exponían repositorios privados adicionales a los ya visibles. Rotación recomendada por exposición previa documentada: `BEL-14` (DeepSeek), `BEL-24` (secretos Vercel `readable-secret`), `BEL-28` (DNS `noiacore.com`).

## Inventario de los 60 repositorios accesibles por API
| Repo | Ficheros | Lenguaje | Licencia | CI | URL |
|---|---:|---|---|---|---|
| `BELENTANI-JUDAS-ERA-FULLSTACK` | 144 | TypeScript | `other` | sí | https://belentani.es/BELENTANI-JUDAS-ERA-FULLSTACK/ |
| `Belentani` | 77 | HTML | `other` | sí | — |
| `Belentani.cv-ai` | 436 | TypeScript | `other` | sí | https://belentanicv-ai.vercel.app/ |
| `Cruzando-el-charco` | 81 | JavaScript | `other` | sí | https://belentani7.github.io/Cruzando-el-charco/ |
| `ManosAbiertas` | 9344 | HTML | `other` | sí | https://www.belentani.es/ManosAbiertas/ |
| `OmniRoute` | 68 | TypeScript | `mit` | sí | https://omniroute.online |
| `ace-step-ui` | 326 | JavaScript | `mit` | sí | https://belentani.es/ace-step-ui/ |
| `agent-linux` | 15 | None | `other` | no | — |
| `aprende-brasil` | 153 | Python | `other` | sí | https://belentani.es/aprende-brasil/ |
| `arte-que-veste` | 204 | HTML | `other` | sí | https://arte-que-veste.vercel.app |
| `assurance-pvcu` | 996 | TypeScript | `other` | sí | https://belentani.es/assurance-pvcu/ |
| `belentani-design` | 47 | JavaScript | `other` | sí | https://belentani7.github.io/belentani-design/ |
| `belentani-forge` | 73 | HTML | `other` | sí | — |
| `belentani-judas-web` | 235 | JavaScript | `other` | sí | https://belentani7.github.io/belentani-judas-web/ |
| `belentani-omega-immersive-portal` | 324 | JavaScript | `other` | sí | — |
| `belentani-portfolio` | 192 | TypeScript | `other` | sí | https://belentani-portfolio.vercel.app |
| `belentani-webgl-engine` | 219 | JavaScript | `other` | sí | https://belentani-webgl-engine.vercel.app |
| `belentani.es` | 649 | JavaScript | `other` | sí | https://belentani.es |
| `belentani7` | 512 | HTML | `other` | sí | https://belentani.es |
| `belentani7.github.io` | 1260 | HTML | `other` | sí | https://belentani7githubio.vercel.app |
| `ctg-psicologia-next` | 223 | TypeScript | `other` | sí | https://belentani.es/ctg-psicologia-next/ |
| `cuidar-conecta-marcia` | 15 | None | `other` | no | — |
| `el-raco-nuevo` | 15 | None | `other` | no | — |
| `entrenador-jorge-bcn` | 357 | TypeScript | `other` | sí | https://belentani.es/entrenador-jorge-bcn/ |
| `fazluiz3d-ecosystem` | 481 | JavaScript | `other` | sí | — |
| `github-profile-proof` | 15 | None | `other` | no | — |
| `gpu-cost-optimizer` | 413 | JavaScript | `other` | sí | https://gpu-cost-optimizer-nu.vercel.app |
| `hbo-noir-icons` | 158 | TypeScript | `other` | sí | https://belentani.es/hbo-noir-icons/ |
| `heyduck` | 17647 | HTML | `other` | sí | https://heyduck.vercel.app |
| `ia-creativa-lab` | 16 | None | `other` | no | — |
| `kepler` | 15 | None | `other` | no | — |
| `keyrotor` | 52 | HTML | `other` | sí | — |
| `llm-vfx-orchestrator` | 405 | JavaScript | `other` | sí | https://llm-vfx-orchestrator.vercel.app |
| `mentorai-windows` | 217 | Python | `other` | sí | — |
| `meta-skill` | 237 | Python | `other` | sí | https://meta-skill-three.vercel.app |
| `michelle-relayze-web` | 182 | TypeScript | `other` | sí | — |
| `mimo_patch` | 184 | Python | `other` | sí | https://belentani.es/mimo_patch/ |
| `music-os-pedro-belentani` | 146 | Python | `other` | sí | — |
| `nemotron-tools` | 628 | CSS | `other` | sí | https://nemotron-tools.vercel.app |
| `neural-git-tui` | 15 | None | `other` | no | — |
| `nexus-os` | 221 | JavaScript | `other` | sí | — |
| `noiacore-site` | 55 | JavaScript | `other` | no | https://noiacore-lab.vercel.app |
| `nuvora` | 94 | Python | `other` | sí | — |
| `omega-web` | 440 | HTML | `other` | sí | https://belentani.es |
| `omniagent` | 353 | Python | `other` | sí | — |
| `open-manus` | 132 | HTML | `other` | sí | https://open-manus-red.vercel.app |
| `open-school` | 1786 | HTML | `other` | sí | https://belentani7.github.io/open-school/ |
| `opendesign` | 178 | HTML | `other` | sí | https://opendesign-iota.vercel.app |
| `premium-factory-api` | 14 | None | `other` | no | — |
| `profile-lint` | 110 | Python | `other` | sí | — |
| `qr-pro-enterprise` | 299 | TypeScript | `other` | sí | https://belentani.es/qr-pro-enterprise/ |
| `safe-exec` | 57 | Python | `other` | sí | — |
| `skills-registry` | 586 | HTML | `other` | sí | https://belentani.es/skills-registry/ |
| `tender-words-connect` | 175 | TypeScript | `other` | sí | https://tender-words-connect.vercel.app |
| `terratrack-isr` | 15 | None | `other` | no | — |
| `trama-trans-bcn` | 15 | None | `other` | no | — |
| `vibe-engine` | 79 | TypeScript | `other` | sí | https://belentani7.github.io/vibe-engine/ |
| `vibe-termux-p30pro` | 14 | None | `other` | no | — |
| `xp` | 15 | None | `other` | no | — |
| `zion` | 101 | HTML | `other` | sí | https://belentani.es/zion/ |

## Registro de assets de Google Drive (IDs reales)
### noiacore_lab
NOIACORE.COM · LAB — Release 1.0 (carpeta `1vOnp17Beht-wBN23qKiTT4F9QUI-5DRc`): 14 capturas `01-portada-intro.png`..`13-movil-spatial.png` (IDs `1HCAU6AxxFONaayYVGEdXVjyP14vLxobh`, `1sn0zgF9zDnI4AhmYSf_8Ho0NTe0DLtGV`, `1paq0Jhg2W6e4TQBWogX7u969HAYZbSJo`, `1KuiRUBoa3BduKJYAloZ8ITucH1V-c3Qo`, `1nzvS3Ub-ibfxZmpr3z50trQATRm-MBlb`, `1Vvh4UEF3or2Al7pojgHx-dFIoe4CSd9X`, `1CpEJTKJWDFvUvR0pXPam2esqKj3MzRuT`, `1mXb5vkM_Wr6Di9DxGcl9_TaHAiHD7ZHz`, `1-vzDbKMA5FJvXtHqNzhTIm71ITRwMHG6`, `1jcZO7000VYtqrKDY_6ZnyJhmDLE-PJXj`, `1lwL3FK6_2_deo1VXqZEgMvzU4MBxd8KZ`, `1UzKPR25P3rmgAICeScy__fFFfg84eU8p`, `1bFiMjYebj5Fsw2IV4O6rOR5f23sXxmyM`), `audit-490545a.json`, `noiacore-lab-1.0-publicado.zip` (`1m9AniC3-VY2HETyxCX167pQyW2b_5s1T`), `ENTREGA · NOIACORE LAB 1.0 · PUBLICADO (0132cf3) · v3`.

### bluesails
BlueSails Fleet · entrega 1.0 (carpeta `1mHLzUkzP3bwXRWBlFMEwF4aeyaI2ifPA`): `bluesails-fleet-1.0.0-src.zip` (`1TDOakvRd8sxBWAk1bW2GQTxOQkN-8v0z`), `bluesails-fleet-1.0.0-deploy.zip`, `bluesails-fleet-1.0.0-standalone.zip`, `bluesails-fleet-1.0.0.git.bundle`, `site-bundle.json` (`17PSp8zTrZe6HYC8Dfpb3f1NG5rjNLMD3`, 111 KB), `ENTREGA.md` (`1oChidJhZM-ihQCNcuCyoDH-mniYdOsAa`), `PRESTASHOP.md` (`1XUBwLsUUUxFbopn1URWqm39k2WnWE4zK`); capturas de flota en `BELENTANI · flota 2027` (`1hwP0ayfCQyBHOWDRdCVaYFenGhtK85Dz`): `galaxia · panel de sector.png` (`19Y5pIrOpIHjrEf19t3f8Lj3qh_xOKHa_`), `secure-t · escritorio.png`, `win-sim · casos.png`.

### visual_refs
BELENTANI - Referencias visuales (`18Si1Civ1UySJpeyaUzUbqoY0UwgenjJG`): `Referencia_01.jpg`..`Referencia_08.jpg` (IDs `10RuhUnFgqHUA9wclNvbQM7hBxQr-urEd`, `1-y3Fljgw88MKM83OAFvtF78atcXXt6Ch`, `1mUFbtedWhhPdwGPRDy69DzapNE0qzqqG`, `1p6Ky0e1qirDuWN35wfIJUTPC9GxPYVuv`, `19oKO6MhAhgz2rCILkFKHw5Aims54K1AD`, `1x_-Bnqt4RpaIa0wufVjkcQkv0TG3kbi-`, `1DRwoVUD3iHOuadXApRGZvippbz_OIHEN`, `1kmhqUQ_oCQTvvFGqhBOXD7XeO0gbM654`) y carpeta `Rostro` (`1yzHSqYMkvPSwIujNFbKas7Mhc0A7hDen`).

### portadas
Arte de portada en `1WsBS4Gg1vLLOJRIzASWiO8Ddx5d-psxS`: `Portada ciberpunk Caballo de Troya al 3%.png` (`1_QL112M5qDdgx-Leou_HV6ENbwHeYIdh`), `Activos bajo luces de neón.png`, `Casanova: Belentani en el spa.png`, `Retrato etéreo en las termas romanas.png`, `Ángel recuperado: retrato de alas restauradas.png`, `Logotipo neón Michelle Relaynze.png`, `Noche urbana en Rambla de Catalunya.png`; además `OMEGA · Póster.svg` (`1Q16ccuucsJVWv_Zt69Q1wi-eCFyAXvst`), `Escaparate de lencería parisiense.png`, `Pasillo comercial con puerta privada.png`.

### musica
03_MUSICA (`1I9MfmnfSdKpu43QSlRHhf74MeYPN-Fhu`): `Judas_MASTER_24bit_48kHz_ALTA_SEL.wav` (`1x1Oni8cS7G5rbCJGm1_7jKTmJDMoEIfw`), `Judas_MASTER_320k_FINAL.mp3`, `La_deuda_Master_24bit_48kHz.wav` (`1586xlEOB7XTSe24cFxOy1x67STCwNIVY`), `Judas_cover_3000.jpg` (`1UM4ny3UEwpvQoaUM_vRLmv0tuhziJTge`), `BELENTANI — SONGWRITING DNA · MASTER UNIFICADO v3.0` (`1p7C1PUW8tnWeFpAt1rCWl0_BFEtC4e1fmw2KAxPegj0`), `LEEME_DISTROKID.txt`, `THE_DARK_GOSPEL_14_TRACK_PRODUCTION_DEMOS.zip`; carpeta `You Wanna Sit On Me` 8D (`1gQXWQSTgK-Zrd92mVfLZysARr0nKxOz9`, mezclas Hybrid/Wide/Pendulum/Phrase2/Phrase4/Circular en MP3 y WAV); `I'm the Queen.wav` (`1yeXI3tMZw5fcmj-Qy1grESswcsm6sJg1`). **Obra protegida: no redistribuir masters ni letras en repos públicos.**

### documental
Fuentes de verdad: `BELENTANI_MEMORIA_MAESTRA_2027-01-02.md` (`1xK-LEN28_maIV4U71xnredIwOqAaRkJr`), `BELENTANI_CONTEXTO_PERSONAL_RESERVADO_2027-01-02.md` (`18gJdUILn1WzCf58wTTug8-MiUtVQgoo4`, NO publicar), `GLOBAL ECOSYSTEM CONSOLIDATION` (`1LR4zc4bbRgktlifEmQ6rJYie7icge33RhpLDPbfypUg`), `GOBIERNO` (`1f4Zq4br4mStGehW6lV0JhomTy-_F2YOlrtaaPaeWxGE`), `PLAN CONSOLIDADO` (`1ac9m-wZ10ndWc3u5PqLEyRtFT6XwxHXKaskSzhGWTPQ`), `RELATORIO GENERAL · Plataforma BELENTANI 2027` (`1Lmenl4uKx419hyfuQrTrx7eqvVirIcDND71Lu2XqdYU`), `FLOTA · 383 repositorios clasificados` (`1QXN68Yoo6lDznyIz7_uh8sf1Xy1TAxAcl75mde2XavQ`), `hallazgos.csv` (`1wA6sPq1gLwf3rJZIetV7eeiycnX_ByJS`), `INDEX · consolidado 2027-01-01.html` (`1rWKqVzYLLV8Q9xicO5LfrNnreYwiopEq3DwvMDqqcanm7Qm1iQp2AeYkYqxvF06u4Omh8R_JhXtYGD1GlS73ggF_LtskcHKQAWaT-eHZoP_ESIlTy6pk4MF2foanc553Qx4xzJre8dxROhrkF7M1b_UyDod-nEOOIn2evKhnfU1SIfVI4peNJco=`), `BELENTANI_WORKSPACE_2026-12-29_MANIFEST.json` (`1ZYdrO0i9pj28mBJ5iOxOmtX80GCa6FKn`) + 28 ZIP de respaldo (74.895 ficheros).


## Cómo usar esta biblioteca
1. Abrir `INDEX.html` (control room futurista con búsqueda, filtros y copia en un clic).
2. Empezar por `00_PROMPT_MAESTRO_UNIVERSAL.md` para el mandato general.
3. Abrir el prompt específico del proyecto en `GITHUB_PUBLICO/`, `FLOTA_PRIVADA/` o `DRIVE_PROYECTOS/` y copiar la sección **9. Prompt ejecutable**.
4. Respetar la Fase 0 de recuperación en repos privados y las fronteras de gobernanza.

## Documentos v3 añadidos

- `00_PROMPT_V3_LEGACY_GRADE.md` — prompt v3 íntegro (fuente canónica, sin modificaciones).
- `00_PROMPT_V3_COMPACTO_CLI.md` — versión compacta de 5.661 caracteres verificados.
- `CONTRATO_EVIDENCIA.md` — máquina de estados, `evidencias.jsonl`, `gates.csv`, T0–T3.
- `SEGURIDAD_Y_ROTACION.md` — incidente de credenciales, orden de ejecución y fuentes normativas.
