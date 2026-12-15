# doc.cheap

> **"Passport, ID card and driver licence recognition API and hosted MCP server."**

| | |
|---|---|
| **Website** | https://doc.cheap/mcp |
| **Docs** | https://doc.cheap/docs |
| **GitHub** | https://github.com/cheap-doc/ocr-mcp |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration](README.md) |
| **License** | Hosted service; MCP server (`@doc-cheap/mcp`), Python/Go/n8n/AI SDK packages are MIT |
| **Verified at** | 2026-12-15 |
| **URL onboarding** | ✅ Works immediately with no login via `https://mcp.doc.cheap/mcp` (public sandbox key `sk_sandbox_public` default); registering gives 100 free recognitions/month. |
| **Disclosure** | Proposed by the doc.cheap maintainer (`cheap-doc`). |

## Official Website

https://doc.cheap/mcp

## Official Repo

https://github.com/cheap-doc/ocr-mcp

## How to Use (Agent Onboarding)

**Interaction pattern:** Remote Streamable HTTP MCP, local stdio MCP (`npx -y @doc-cheap/mcp`), or synchronous REST API

Connect any MCP client directly to `https://mcp.doc.cheap/mcp` with no login required (defaults to the public sandbox key `sk_sandbox_public` for test images). For production keys (100 free recognitions every month, then $0.01 per recognized document), pass `Authorization: Bearer <key>` or `X-Doc-Cheap-Api-Key: <key>`. Agents can discover every endpoint and schema automatically via `https://doc.cheap/.well-known/mcp/server-card.json`, `https://doc.cheap/.well-known/agent-card.json`, `https://doc.cheap/.well-known/api-catalog`, `https://doc.cheap/.well-known/search?q=passport`, and `https://doc.cheap/llms.txt`.

```bash
# Hosted Streamable HTTP MCP (zero-login sandbox default):
claude mcp add --transport http doc-cheap https://mcp.doc.cheap/mcp

# Local stdio MCP:
npx -y @doc-cheap/mcp

# Agent search over docs (returns Markdown):
curl -sS "https://doc.cheap/.well-known/search?q=idempotency"
```

## Agent Skills

**Status:** ✅ Available

```bash
curl -sS https://doc.cheap/.well-known/agent-skills/index.json
```

| Skill | What It Teaches the Agent |
|---|---|
| `passport-ocr` | How to recognize passports, national IDs, and driver licences via `POST /v1/scans` or hosted MCP with zero-retention defaults, ICAO 9303 MRZ validation, and `Idempotency-Key` safe retries ([SKILL.md](https://doc.cheap/.well-known/agent-skills/passport-ocr/SKILL.md)) |

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | https://mcp.doc.cheap/mcp |
| **Transport** | Streamable HTTP (hosted) and stdio (`@doc-cheap/mcp` on npm) |
| **Auth** | Optional `X-Doc-Cheap-Api-Key` or `Authorization: Bearer <key>`; omitted key uses public sandbox (`sk_sandbox_public`) |
| **Tools** | `scan_document`, `check_balance`, `search_docs`, `list_scans`, `get_scan`, `delete_scan` — each with output schemas and `readOnlyHint`/`destructiveHint`/`idempotentHint` annotations ([guide](https://doc.cheap/docs/guides/use-the-mcp-server)) |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, VS Code, Windsurf, Gemini CLI, Kiro, and any MCP client |

## What It Does

An agent submits a photo of a passport, national ID card, or driver licence (as `image_base64`, `image_url`, or fenced local `image_path`) and receives structured JSON in a single synchronous HTTP response: parsed ICAO 9303 MRZ lines, verified check digits, cross-checked visual inspection zone fields, a `meta.billed` boolean (unrecognized documents are never charged), and optional portrait crops.

Every public page supports `Accept: text/markdown` content negotiation, and the site publishes RFC 9727 `/.well-known/api-catalog`, A2A `/.well-known/agent-card.json`, `/.well-known/agent-skills/index.json`, `/.well-known/ai-catalog.json`, `/.well-known/poppy.json`, `/.well-known/search`, and WebMCP tools on `/mcp`.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Hosted Streamable HTTP MCP server (`https://mcp.doc.cheap/mcp`), dedicated `/mcp` landing page, and full well-known discovery stack (`/.well-known/mcp/server-card.json`, `/.well-known/agent-card.json`, `/.well-known/api-catalog`, `/.well-known/agent-skills/index.json`, `/.well-known/search`). https://doc.cheap/mcp |
| **Agent-specific primitive** | Synchronous `scan_document` tool with structured JSON output schema, `meta.billed` flag, `Idempotency-Key` safe retries, `retain_hours: 0` zero-retention default, and bundled offline `search_docs` + `doccheap://docs/{+slug}` Markdown resources. https://doc.cheap/docs/guides/use-the-mcp-server |
| **Autonomy-compatible control plane** | Zero-login sandbox works on the first call; `check_balance` lets an agent verify credits before a batch; `Idempotency-Key` guarantees retries never double-charge; `402 insufficient_credits` refuses before scanning so the balance never goes negative. https://doc.cheap/docs/reference/idempotency |
| **M2M integration surface** | OpenAPI 3.1 spec (`https://doc.cheap/openapi.yaml`), hosted Streamable HTTP MCP, stdio MCP (`@doc-cheap/mcp`), Python/Go/AI SDK/n8n packages, `Accept: text/markdown` negotiation, and `/.well-known/search`. https://doc.cheap/docs |
| **Identity / delegation** | Scoped API keys (`sk_live_*`, `sk_sandbox_*`) with independent rotation; `X-Doc-Cheap-Api-Key` header prevents collisions with proxy `Authorization` headers; `DOC_CHEAP_IMAGE_ROOT` and SSRF URL guard fence local and remote image reads; zero-retention default prevents PII persistence. https://doc.cheap/docs/concepts/data-retention-and-privacy |

## Primary Primitives

| Primitive | Description |
|---|---|
| **`scan_document` (`POST /v1/scans`)** | Synchronous passport/ID/driver-licence OCR returning structured MRZ + visual fields and `meta.billed` |
| **`check_balance` (`GET /v1/usage`)** | Read remaining free and paid credits before running a batch |
| **`search_docs` & `/.well-known/search`** | Ranked Markdown search across all API docs, field definitions, and error codes |
| **`list_scans` / `get_scan` / `delete_scan`** | Paginated history inspection and permanent deletion for retained scans |
| **Agent discovery manifest set** | `server-card.json`, `api-catalog`, `agent-card.json`, `agent-skills/index.json`, `ai-catalog.json`, `poppy.json`, WebMCP |

## Autonomy Model

1. The agent discovers capabilities via `/.well-known/mcp/server-card.json` or `/.well-known/api-catalog`.
2. It connects to `https://mcp.doc.cheap/mcp` (immediately usable with `sk_sandbox_public` or with an account key).
3. Before a batch, it calls `check_balance` to confirm available credits.
4. For each document, it calls `scan_document` with an `idempotency_key` and `retain_hours: 0` (default) and inspects `status` and `meta.billed`.
5. On an unfamiliar error code, it queries `search_docs` or `/.well-known/search?q=<code>` instead of guessing.

## Identity and Delegation Model

- Each API key is scoped to one account and can be rotated independently without interrupting other keys.
- `X-Doc-Cheap-Api-Key` is accepted alongside `Authorization: Bearer` so proxies and agent gateways can keep their own `Authorization` header.
- Local file reads (`image_path`) are disabled by default until `DOC_CHEAP_IMAGE_ROOT` is explicitly configured; `image_url` blocks non-HTTPS schemes, private/loopback IPs, and payloads over 25 MB.
- Zero-retention (`retain_hours: 0`) is the default: document images are never written to durable storage unless explicitly requested.

## Protocol Surface

| Interface | Detail |
|---|---|
| REST API | `https://api.doc.cheap/v1/*` with OpenAPI 3.1 at `https://doc.cheap/openapi.yaml` |
| Hosted MCP | `https://mcp.doc.cheap/mcp` (Streamable HTTP) |
| Local MCP | `npx -y @doc-cheap/mcp` (stdio, npm `@doc-cheap/mcp`) |
| Discovery | `/.well-known/mcp/server-card.json`, `/.well-known/api-catalog`, `/.well-known/agent-card.json`, `/.well-known/agent-skills/index.json`, `/.well-known/ai-catalog.json`, `/.well-known/poppy.json`, `/.well-known/search` |
| Docs for agents | `https://doc.cheap/llms.txt`, `https://doc.cheap/docs/llms-full.txt`, `Accept: text/markdown` on public pages |

## Human-in-the-Loop Support

The MCP server annotates every tool with `readOnlyHint`, `destructiveHint`, and `idempotentHint`: read-only tools (`check_balance`, `search_docs`, `list_scans`, `get_scan`) can be auto-approved, while `scan_document` (spends credit) and `delete_scan` (`destructiveHint: true`) prompt for confirmation in clients that honour MCP tool hints.

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic cloud OCR (Vision / Textract)** | Returns unstructured text blocks without ICAO 9303 MRZ check-digit verification, visual-vs-MRZ cross-checks, MCP tools, or a zero-billing guarantee on unreadable images. |
| **Browser-only KYC widget** | Requires an interactive human camera flow and cannot be invoked headlessly by an agent over MCP or synchronous HTTP. |

## Use Cases

- **Agentic travel and hotel check-in** — extract passport fields and verify ICAO 9303 check digits during automated guest onboarding.
- **Compliance and KYC intake pipelines** — validate ID documents with `retain_hours: 0` zero-retention and `Idempotency-Key` safe retries.
- **Document expiry monitoring** — read expiry dates and days remaining via the built-in `check_document_expiry` MCP prompt.
- **Self-healing error handling** — query `search_docs` or `/.well-known/search` to resolve API error codes without human intervention.
