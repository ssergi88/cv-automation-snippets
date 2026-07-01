# Catálogo de Plantillas n8n — [mi agencia]

> Leer ANTES de proponer cualquier implementación a un cliente.
> Pregunta que responde: "¿tengo ya una plantilla que hace esto? → reutilizo y cambio 3-4 cosas."

---

## TPL_001 · Generador de Vídeos Virales

**Archivo:** `TPL_001_generador-videos-virales.json`

**Función:** Google Sheet con ideas → guión GPT-4 → imagen DALL-E 3 → vídeo D-ID (avatar hablando) → publicación automática en 8 redes. ~4 min/vídeo · ~$0.40/vídeo.

**Cuándo reutilizarla**
- Cliente quiere producción de vídeo sin grabar él mismo (infoproductos, marca personal, agencia de contenidos)
- Flujo constante de ideas que alimentar a redes sin equipo de producción
- Modelo de negocio agencia: $997/mes al cliente · coste operativo ~$40/100 vídeos

**Qué tocar para adaptarla**
1. Voz D-ID: `voice_id` en el nodo D-ID (`es-ES-ElviraNeural`, `es-ES-AlvaroNeural`, `es-MX-DaliaNeural` u otros Azure TTS)
2. Prompt GPT-4 (guión): ajustar tono, duración (45-60 s por defecto), idioma o sector
3. Redes activas: deshabilitar nodos de plataformas que el cliente no usa (clic derecho → Disable)
4. Google Sheet: conectar al Sheet del cliente con columnas `idea_video / status / video_url / fecha`

**Qué necesita**
| Credencial | Cómo se configura | Coste estimado |
|---|---|---|
| Google OAuth2 | Credencial n8n (Sheets + Drive) | Gratis |
| `{{OPENAI_API_KEY}}` | Credencial n8n OpenAI | ~$0.10/vídeo |
| `{{DID_API_KEY}}` | Header Auth · valor: `Basic {{DID_API_KEY}}` | ~$0.29/vídeo |
| `{{BLOTATO_API_KEY}}` | Credencial n8n Blotato | Gratis según plan |
| Gmail OAuth2 | Credencial n8n Gmail (alertas error, opcional) | Gratis |

**Solapamiento con TPL_004:** ambas generan contenido para redes. TPL_001 crea vídeo desde cero sin material previo. TPL_004 transforma una foto que el cliente ya tiene. → Si el cliente **tiene fotos**: TPL_004. Si quiere **contenido sin grabar**: TPL_001.

**Estado:** ✅ Descripción validada · ⏳ JSON pendiente de scrubeo

---

## TPL_002 · Recepcionista Virtual WhatsApp (Agente IA)

**Archivo:** `TPL_002_recepcionista-whatsapp-agente.json`

**Función:** Webhook WhatsApp (Evolution API) → filtra grupos → detecta tipo (texto/audio) → transcribe con Whisper → AI Agent GPT-4o con 10 herramientas (4 Google Calendar + 5 Google Sheets + escalar a humano Gmail) + guardrails PII entrada/salida → responde por WhatsApp.

**Cuándo reutilizarla**
- Cliente con atención por WhatsApp y agenda de citas: dental, fisio, psicólogo, peluquería, asesoría, gym
- Quiere automatizar recepción sin contratar recepcionista o CRM caro
- **Vitrina de seguridad de [mi agencia]**: tiene guardrails PII + sanitización de texto → usar en demos para mostrar principio Seguridad = confianza como diferenciador

**Qué tocar para adaptarla**
1. System Prompt del agente: nombre del asistente (hoy "Sofía"), dirección, horarios, servicios y duración por tipo de cita
2. Google Sheet: ajustar nombres de columnas de hojas `Pacientes` y `Citas` al sector del cliente
3. Path del webhook: cambiar `[cliente]-whatsapp` por identificador del cliente
4. Gmail escalado: cambiar email destinatario al equipo del cliente

**Qué necesita**
| Credencial | Cómo se configura | Coste estimado |
|---|---|---|
| `{{EVOLUTION_API_URL}}` + `{{EVOLUTION_API_KEY}}` | Credencial n8n Evolution API | Según plan |
| `{{OPENAI_API_KEY}}` | Credencial n8n OpenAI (GPT-4o + Whisper) | ~$0.05-0.15/conversación |
| Google Calendar OAuth2 | Credencial n8n (ver/crear/actualizar/eliminar) | Gratis |
| Google Sheets OAuth2 | Credencial n8n (pacientes + citas) | Gratis |
| Gmail OAuth2 | Credencial n8n Gmail (escalado a humano) | Gratis |

**Estado:** ✅ Descripción validada · ⏳ JSON pendiente de scrubeo

---

## TPL_003 · Prospector Email B2B

**Archivo:** `TPL_003_prospector-email-b2b.json`

**Función:** Schedule trigger → GPT-3.5 genera "búscame [nicho] en [ciudad]" → Google Places API (hasta 20 negocios) → loop: filtra redes sociales → scrapea web → extrae emails reales (descarta genéricos `info@`, `contacto@`...) → elimina duplicados → guarda en Google Sheet con estado `Sin enviar / Enviado / Respondido`.

**Cuándo reutilizarla**
- [mi agencia] necesita construir lista de leads para outreach propio
- Cliente B2B necesita pipeline de prospección constante sin comprar BBDD de leads
- Combo natural con TPL_002: prospectas con TPL_003 → le vendes TPL_002 al lead captado

**⚠️ Seguridad crítica — inline key:** la API key de Google Places va **directamente en el header del nodo HTTP Request** (`X-Goog-Api-Key`), no en credenciales de n8n. Al importar el JSON → scrubear a `{{GOOGLE_PLACES_API_KEY}}` antes de cualquier commit.

**Qué tocar para adaptarla**
1. Prompt GPT-3.5: cambiar lista de nichos y provincias según el mercado objetivo
2. `{{GOOGLE_PLACES_API_KEY}}`: introducir en el header del nodo `Scrapeo Google Maps` (no es credencial n8n)
3. Schedule Trigger: ajustar intervalo (5-10 min recomendado para no saturar Places API)
4. Filtros de emails: añadir/quitar prefijos genéricos según el sector (ej: restaurantes → quitar `reservas`)

**Qué necesita**
| Credencial | Cómo se configura | Coste estimado |
|---|---|---|
| `{{OPENAI_API_KEY}}` | Credencial n8n OpenAI (GPT-3.5 Turbo) | ~$0.002/ejecución |
| `{{GOOGLE_PLACES_API_KEY}}` | **Inline en nodo HTTP** (no credencial n8n) | ~$0.032/búsqueda ($200 gratis/mes) |
| Google Sheets OAuth2 | Credencial n8n (guardar leads) | Gratis |

**Coste referencia:** 6 ejecuciones/h × 24 h × 30 d → ~$147/mes · ~80.000 leads potenciales.

**Estado:** ✅ Descripción validada · ⏳ JSON pendiente de scrubeo · ⚠️ API key inline

---

## TPL_004 · Transformador de Fotos para Redes (kie.ai)

**Archivo:** `TPL_004_transformador-fotos-redes.json`

**Función:** Telegram → foto de producto → Blotato (URL pública) → GPT-4o identifica objeto → GPT-4o genera copies para LinkedIn/Instagram/Facebook → kie.ai transforma foto en imagen editorial de lujo → polling de estado (retry automático) → publica en Instagram con copy generado. ~1-2 min/publicación · ~$0.06-0.08/publicación.

**Cuándo reutilizarla**
- Cliente con producto físico que fotografía con móvil y quiere aspecto editorial sin fotógrafo
- Sectores: e-commerce, decoración, joyería, moda, restauración → foto rápida → contenido profesional
- **Fácil de vender**: demo en vivo con el móvil del cliente, resultado visible en 2 minutos

**⚠️ Seguridad:** la API key de kie.ai va **inline** en los nodos `Crear imagen` y `Traer imagen` (Header `Authorization: Bearer ...`). Scrubear a `{{KIE_AI_API_KEY}}` al importar el JSON.

**Qué tocar para adaptarla**
1. Prompt `copywritter`: cambiar sector, valores de marca y perfil de cliente objetivo (hoy: accesorios hogar lujo)
2. Prompt `Crear imagen` (kie.ai): cambiar estilo visual según la marca (hoy: luxury magazine → adaptar a flat lay joyería, editorial moda, foto gastronómica...)
3. Nodo `Create post` (Blotato): cambiar Account ID al Instagram del cliente; duplicar nodo para añadir LinkedIn/Facebook si el cliente los usa
4. `{{KIE_AI_API_KEY}}`: introducir en los dos nodos HTTP de kie.ai

**Qué necesita**
| Credencial | Cómo se configura | Coste estimado |
|---|---|---|
| `{{TELEGRAM_BOT_TOKEN}}` | Credencial n8n Telegram API | Gratis |
| `{{OPENAI_API_KEY}}` | Credencial n8n OpenAI (GPT-4o análisis + copy) | ~$0.03/publicación |
| `{{KIE_AI_API_KEY}}` | **Inline en nodos HTTP** (no credencial n8n) | ~$0.02-0.05/imagen |
| `{{BLOTATO_API_KEY}}` | Credencial n8n Blotato | Gratis según plan |

**Solapamiento con TPL_001:** ver nota en TPL_001.

**Estado:** ✅ Descripción validada · ⏳ JSON pendiente de scrubeo · ⚠️ API key inline (kie.ai)

---

## Mapa de solapamientos

| Si el cliente necesita... | Plantilla |
|---|---|
| Vídeos para redes sin grabar ni tener material | TPL_001 |
| Transformar fotos de producto en contenido editorial | TPL_004 |
| Atención automatizada por WhatsApp con gestión de citas | TPL_002 |
| Construir lista de leads B2B con emails reales | TPL_003 |
| Leads B2B + atención automática al contactarlos | TPL_003 → TPL_002 (combo) |

---

## La Regla del Sistema

### Nomenclatura
```
{PREFIJO}_{NUM}_{descripcion-kebab}.json
```
- `CS_` = [negocio de coaching]
- `TPL_` = [mi agencia] / proyectos de cliente
- `NUM` = correlativo 3 dígitos (001, 002, 003...)
- `descripcion-kebab` = 2-4 palabras que describen la **función**, no el cliente

### Añadir una plantilla nueva al catálogo
Ficha mínima obligatoria:
- **Función** — qué hace de A a Z en una línea
- **Cuándo reutilizarla** — caso de uso del cliente que activa esta plantilla
- **Qué tocar para adaptarla** — exactamente 3-4 puntos configurables
- **Qué necesita** — tabla: credencial · cómo se configura · coste estimado
- **Estado** — `✅ JSON scrubado` | `⏳ JSON pendiente` | `⚠️ API key inline`
