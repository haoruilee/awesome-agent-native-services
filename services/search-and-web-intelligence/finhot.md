# FinHot

> **"Curated China and global financial market updates, clustered by story across primary filings and financial wires, with a daily brief published daily at 08:00 UTC+8."**

| | |
|---|---|
| **Website** | https://finhot.wangdada8208.xyz/en |
| **Docs** | https://finhot.wangdada8208.xyz/en/agent |
| **GitHub** | https://github.com/wangdada8208/finhot-mcp |
| **License** | MIT (docs/reference repo); hosted service closed source |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **Interest disclosure** | Submitted by `wangdada8208`, the operator of FinHot |
| **Latest-month signal** | Checked 2026-12-26 (re-verified 2026-12-27 in PR): [en](https://finhot.wangdada8208.xyz/en), [en/agent](https://finhot.wangdada8208.xyz/en/agent), [en/llms.txt](https://finhot.wangdada8208.xyz/en/llms.txt), [llms.txt](https://finhot.wangdada8208.xyz/llms.txt), [openapi-v1.json](https://finhot.wangdada8208.xyz/openapi-v1.json) (OpenAPI 3.1.0, v4.0.0, 25 read-only paths, `security: [{}]`), [en/feed.xml](https://finhot.wangdada8208.xyz/en/feed.xml) (50 items), and `/api/health` all returned HTTP 200; remote Streamable HTTP MCP `https://finhot.wangdada8208.xyz/api/mcp` returned HTTP 200 on `initialize` (`finhot` `4.0.0`, `protocolVersion: 2024-11-05`) and `tools/list` (7 read-only tools); [wangdada8208/finhot-mcp](https://github.com/wangdada8208/finhot-mcp) SPDX MIT |
| **Verified at** | 2026-12-26 |

---

## Official Website

https://finhot.wangdada8208.xyz/en

Chinese edition: https://finhot.wangdada8208.xyz/zh

---

## Official Repo

https://github.com/wangdada8208/finhot-mcp

The documentation repository (`wangdada8208/finhot-mcp`) holds MIT-licensed integration guides, client configs, methodology notes, and GitHub mirrors of the OpenAPI specification (`docs/openapi-v1.json`) and full integration guide (`docs/llms-full.txt`). The hosted ingestion, clustering, translation, and summarization backend is closed source.

---

## ⭐ How to Use (Agent Onboarding)

> **⭐ URL Onboarding — an agent can read one URL and query current bilingual financial news immediately. No account, no sign-in, and no API key are required.**

**Interaction pattern:** URL Onboarding + Remote Streamable HTTP MCP

**One-sentence instruction:**

```
Read https://finhot.wangdada8208.xyz/en/llms.txt and follow the instructions.
```

Connect the anonymous read-only remote MCP server directly:

```bash
claude mcp add --transport http finhot https://finhot.wangdada8208.xyz/api/mcp
```

Or read the agent-oriented Markdown index directly with no setup:

```bash
curl --compressed "https://finhot.wangdada8208.xyz/api/v1/agent?lang=en"
```

---

## Agent Skills

**Status:** ⚠️ Not yet published

No standalone `SKILL.md` package is published on skills registries yet. Agents connect via URL Onboarding (`/en/llms.txt`, `/api/v1/agent?lang=en`), remote Streamable HTTP MCP (`/api/mcp`), OpenAPI 3.1 REST endpoints, or bilingual RSS feeds.

Search community skills: `npx clawhub@latest search finhot`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Public endpoint** | `https://finhot.wangdada8208.xyz/api/mcp` |
| **Transport** | Remote Streamable HTTP |
| **Server** | `finhot` `4.0.0`, `protocolVersion: 2024-11-05`. Checked 2026-12-26 |
| **Tools (7 read-only)** | `finhot_get_latest`, `finhot_search`, `finhot_get_hot_topics`, `finhot_get_story`, `finhot_get_daily`, `finhot_get_weekly`, `finhot_get_monthly` |
| **Auth** | None (anonymous, read-only, no API key required) |
| **Repo** | https://github.com/wangdada8208/finhot-mcp (MIT docs & configs) |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, and other Streamable HTTP MCP clients |

---

## What It Does

FinHot is a free, bilingual (English and Chinese) financial and tech market intelligence service covering China and global primary filings and financial news wires. It clusters multiple reports of the same developing event into unified stories, produces structured daily/weekly/monthly briefings, and exposes every dataset through anonymous read-only agent interfaces alongside a companion human web UI.

AI agents can read `/en/llms.txt` or `/api/v1/agent?lang=en` for clean Markdown instructions, call 7 read-only tools over remote Streamable HTTP MCP (`/api/mcp`), query 25 documented REST API v1 GET endpoints (`/openapi-v1.json`) with CORS enabled (`Access-Control-Allow-Origin: *`), or subscribe to bilingual RSS feeds. Every item retains links to the original third-party source.

Because titles, story clustering, translations, and summaries are AI-assisted from third-party sources, agents and operators should verify primary filings and original source links before acting on market-sensitive claims.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Live English manifest (`https://finhot.wangdada8208.xyz/en/llms.txt`): "All endpoints are anonymous, read-only, and require no API key (interface version 4.0.0)." Dedicated Agent Access guide at `https://finhot.wangdada8208.xyz/en/agent` |
| **Agent-specific primitive** | Task-oriented Markdown endpoint `/api/v1/agent?lang=en`, clustered story timelines (`finhot_get_story`), multi-source trending topics (`finhot_get_hot_topics`), and snapshot+cursor incremental sync (`/api/v1/selected/snapshot` and `/api/v1/selected/changes`) |
| **Autonomy-compatible control plane** | Zero-key public tier across MCP, REST API v1, Agent Markdown, and RSS. No signup, OAuth flow, or wallet setup is required for the first call. Polling honors `Cache-Control` `s-maxage`, `ETag`/`If-None-Match` (`304`), and `Retry-After` on `429`/`503` |
| **M2M integration surface** | Remote Streamable HTTP MCP (`/api/mcp`), OpenAPI 3.1.0 (`/openapi-v1.json`, 25 read-only paths, `security: [{}]`), RFC 9727 `/.well-known/api-catalog`, `/.well-known/apis.json`, `/en/llms.txt`, `/en/llms-full.txt`, and bilingual RSS |
| **Identity / delegation** | Strictly read-only and anonymous. No user accounts, delegated credentials, write operations, webhooks, or push streams exist |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **finhot_get_latest** | Recent curated or full-stream financial news items (`lang: "en"` or `"zh"`, window/category/region filters) |
| **finhot_search** | Keyword search across indexed bilingual financial updates with source links |
| **finhot_get_hot_topics** | Top 10 48-hour stories ranked by multi-source discussion, returning `storyId` and `links.storyApi` |
| **finhot_get_story** | Chronological multi-source timeline and evolving AI synthesis for one clustered event |
| **finhot_get_daily / weekly / monthly** | Structured briefings published daily (08:00 UTC+8), weekly (Mon 10:00 UTC+8), and monthly (1st 10:30 UTC+8) |
| **selected/snapshot & changes** | Full curated snapshot followed by cursor-based incremental additions, edits, and withdrawals |

---

## Autonomy Model

1. The agent reads `https://finhot.wangdada8208.xyz/en/llms.txt` or `https://finhot.wangdada8208.xyz/api/v1/agent?lang=en`.
2. It connects to `https://finhot.wangdada8208.xyz/api/mcp` or issues anonymous `GET` requests under `/api/v1/*` with `Accept-Encoding: gzip` and `If-None-Match`.
3. It retrieves clustered stories, trending topics, searches, or dated briefings, retaining original source URLs for citation.
4. No human account creation, API key provisioning, or login handoff occurs at any point.

---

## Identity and Delegation Model

- All public endpoints are anonymous and read-only (`"security": [{}]` in OpenAPI 3.1.0 with no `components.securitySchemes`).
- No accounts, OAuth tokens, API keys, or write/action endpoints exist.
- Abuse protection relies on standard HTTP caching (`s-maxage`, `304`), `429`/`503` with `Retry-After`, and edge rate limiting rather than user credentials.
- No push channels (webhooks, SSE push, or streaming subscriptions) are offered; consumers poll on interval.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL onboarding | `https://finhot.wangdada8208.xyz/en/llms.txt` (`llms-full.txt`, Chinese `/llms.txt`) |
| Agent Markdown | `https://finhot.wangdada8208.xyz/api/v1/agent?lang=en` |
| Remote MCP | `https://finhot.wangdada8208.xyz/api/mcp` (Streamable HTTP, 7 read-only tools, no auth) |
| REST / OpenAPI | `https://finhot.wangdada8208.xyz/openapi-v1.json` (OpenAPI 3.1.0, v4.0.0, 25 GET paths, CORS `*`) |
| Discovery | `/.well-known/api-catalog` (RFC 9727), `/.well-known/apis.json`, `/apis.json` |
| RSS Feeds | `/en/feed.xml`, `/en/feed/full.xml`, `/en/feed/all.xml`, `/en/feed/daily.xml`, `/en/feed/weekly.xml`, `/en/feed/monthly.xml` (and Chinese equivalents) |
| Terms / Privacy | `https://finhot.wangdada8208.xyz/terms` · `https://finhot.wangdada8208.xyz/privacy` |

---

## Human-in-the-Loop Support

No human approval is needed to connect or query FinHot because every endpoint is read-only and anonymous. A human review step is appropriate at the consuming agent's boundary before acting on financial news summaries, since clustering and summaries are AI-assisted and should be verified against the linked primary sources.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Human financial news sites or paywalled terminals** | Built for browser reading behind logins, cookies, or anti-bot walls; no zero-key MCP server, OpenAPI 3.1 spec, or cursor-based incremental sync |
| **Generic web search APIs** | Return raw SERP-style blue links for any keyword rather than pre-clustered bilingual financial story timelines, scheduled briefings, and incremental withdrawal-aware change feeds |

---

## Use Cases

- **Bilingual market monitoring** — track China and global regulatory, macro, and corporate updates via `finhot_get_latest` and `finhot_get_hot_topics` with `lang: "en"` or `"zh"`.
- **Event timeline synthesis** — retrieve all linked wire reports for one developing market story via `finhot_get_story`.
- **Scheduled research briefings** — ingest daily, weekly, and monthly structured digests over MCP, REST, or RSS without managing API keys.
- **Withdrawal-aware local mirror** — maintain a local cache of curated financial items using `/api/v1/selected/snapshot`, `/api/v1/selected/changes`, and `If-None-Match` revalidation.
