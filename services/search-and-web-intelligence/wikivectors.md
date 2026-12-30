# WikiVectors

> **"The cost-effective way to make your AI smarter."**

| | |
|---|---|
| **Website** | https://wikivectors.com |
| **Docs** | https://wikivectors.com/docs |
| **GitHub** | https://github.com/wikivectors/wikivectors-js |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/wikivectors/wikivectors-js?style=social)](https://github.com/wikivectors/wikivectors-js) |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Hosted search/ranking backend proprietary; SDKs, CLI/MCP launcher & Agent Skills MIT |
| **Verified at** | 2026-12-29 |
| **Maintainer disclosure** | Affiliated contribution submitted by the WikiVectors team (Bionics LLC), which operates WikiVectors and benefits financially from paid credit packs. This is not an independent review. |

---

## Official Website

https://wikivectors.com

---

## Official Repo

https://github.com/wikivectors/wikivectors-js — MIT JS/TS SDK and stdio MCP launcher (`npx -y wikivectors`)

https://github.com/wikivectors/wikivectors-python — MIT Python SDK and CLI/MCP launcher (`uvx wikivectors mcp`)

https://github.com/wikivectors/wikivectors-go — MIT Go SDK

https://github.com/wikivectors/skills — MIT Agent Skills (`SKILL.md`)

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** ⭐ URL Onboarding + hosted Streamable HTTP MCP (keyless 20/hr try mode, or OAuth 2.1 / Bearer API key for higher volume)

**One-sentence instruction:**
```
Read https://wikivectors.com/llms.txt and follow the instructions.
```

You can also read the skill directly at `https://wikivectors.com/.well-known/skills/wikivectors/SKILL.md`.

**Keyless MCP (no account or key required, 20 calls/hr per IP):**

```json
{
  "mcpServers": {
    "wikivectors": {
      "url": "https://wikivectors.com/mcp",
      "headers": {
        "X-WikiVectors-Keyless": "1"
      }
    }
  }
}
```

Higher-volume access (**1,000 free calls/month**, no credit card required; then prepaid credits at **$1 per 1,000 calls**, starting at $5, never expire) requires one-time email approval (`POST /v1/keys/agent` or the `get_key` MCP tool) or OAuth 2.1 + DCR (`https://wikivectors.com/mcp/connect`).

---

## Agent Skills

**Status:** ✅ Published — `wikivectors` (MIT) at [`wikivectors/skills`](https://github.com/wikivectors/skills) and served from `https://wikivectors.com/.well-known/skills/wikivectors/SKILL.md`

```bash
npx skills add wikivectors/skills
```

| Skill | What It Teaches the Agent |
|---|---|
| `wikivectors` | Grounding answers in current English Wikipedia via WikiVectors search, cited answers, claim verification, facts/tables, change feeds, and CC BY-SA 4.0 revision permalinks |

Discovery index: https://wikivectors.com/.well-known/agent-skills/index.json

---

## MCP

**Status:** ✅ Available (hosted Streamable HTTP + stdio launcher)

| Detail | Value |
|---|---|
| **Hosted Endpoints** | `https://wikivectors.com/mcp` (keyless `20/hr` with `X-WikiVectors-Keyless: 1`, or Bearer key) · `https://wikivectors.com/mcp/connect` (OAuth 2.1 + DCR) |
| **Server Card** | https://wikivectors.com/.well-known/mcp/server-card.json (`com.wikivectors/search`) |
| **MCP Repo (stdio)** | https://github.com/wikivectors/wikivectors-js (`npx -y wikivectors`) · Python (`uvx wikivectors mcp`) |
| **Transport** | Streamable HTTP, stdio |
| **Auth** | Keyless `20/hr` (`search_wikipedia`, `get_pages`), API key (`Authorization: Bearer wv_live_...`), or OAuth 2.1 + DCR |
| **Tools (11)** | `search_wikipedia` · `get_pages` · `get_page_facts` · `get_page_tables` · `identify` · `find_titles` · `find_similar` · `answer_question` · `watch_page` · `changes_since` · `get_key` |
| **Prompts (5) & Resources (5)** | 5 workflow prompts, 2 static + 3 templated resources, plus live title completions |
| **Compatible Clients** | Claude Desktop, Claude Code, Cursor, VS Code, Codex, Gemini CLI, LM Studio, Goose, OpenCode, Zed, Cline |

---

## What It Does

WikiVectors is a search API and hosted MCP server for current English Wikipedia, built for AI apps and agents. One call returns short, citable Wikipedia paragraphs — each with title, section, link, revision ID, and CC BY-SA 4.0 license attribution — ranked by hybrid keyword and semantic search with neural reranking. The index follows live Wikipedia edits within the hour.

Beyond passage retrieval (`POST /v1/search`), WikiVectors exposes single-call cited answers and batch claim verification (`POST /v1/answer`, up to 10 typed `checks`), infobox facts, structured tables, entity disambiguation, hourly change cursors, and webhook page watches. Agents can try it keyless over MCP (20 calls/hour) or use a free 1,000 calls/month account key or OAuth 2.1 connection, followed by prepaid credits at $1 per 1,000 calls.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage title: *"WikiVectors · Wikipedia search API for AI apps"*; tagline: *"The cost-effective way to make your AI smarter."* (https://wikivectors.com/). `llms.txt`: *"Search API for current English Wikipedia. One call returns short, citable paragraphs (title, section, text, link, revision id, license), ranked by a mix of keyword and meaning search."* (https://wikivectors.com/llms.txt) |
| **Agent-specific primitive** | Budget-capped hybrid + neural-reranked passages (`POST /v1/search` with `min_match`, `max_chars`, `page_id`/`page_ids` scoping, revision permalinks), single-call answer + batch claim verification (`POST /v1/answer` with up to 10 `checks`), structured infobox facts/tables, entity disambiguation (`POST /v1/identify`), hourly change cursors (`GET /v1/changes`), webhook watches (`POST /v1/watches`), and agent key requests (`POST /v1/keys/agent` / `get_key`) |
| **Autonomy-compatible control plane** | Keyless MCP (`20 calls/hr`) works with zero setup. Once configured with an email-approved API key (`wv_live_...`) or OAuth 2.1 token, agents run searches, fact checks, lookups, and watches autonomously with no per-call human confirmation. Hard spend caps: 1,000 free calls/month, then prepaid credits ($1/1,000, starting at $5, never expire) reported via `X-Credits-Remaining` and `X-RateLimit-*` headers |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`/mcp`, `/mcp/connect`), stdio MCP/CLI (`npx -y wikivectors`, `uvx wikivectors mcp`), REST API + OpenAPI 3.1 (`/openapi.json`), MIT SDKs (Python, JS/TS, Go), `llms.txt`, RFC 9727 API catalog (`/.well-known/api-catalog`), MCP Server Card, Agent Skills (`SKILL.md`), and `Accept: text/markdown` content negotiation |
| **Identity / delegation** | Read-only Wikipedia retrieval (aside from registering email-approved agent keys and webhook watches for the caller's own account). Auth uses account-scoped `wv_live_...` keys, OAuth 2.1 client tokens, or IP-rate-limited keyless MCP (`20/hr`). Responses include a `request_id` and usage is tracked per key. **Honest boundaries:** no per-agent KYA identity or sub-agent delegation hierarchy; hosted search/ranking backend is proprietary (SDKs, CLI/MCP launcher, and Agent Skills are MIT); submitted by affiliated operator Bionics LLC |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Hybrid passage retrieval** (`POST /v1/search`) | Ranked, citable Wikipedia paragraphs with `revision_id`, CC BY-SA 4.0 `permalink`, neural reranker `match` score, `min_match` relevance cutoff, `page_id`/`page_ids` scoping, and `max_chars` prompt-budget cap |
| **Answer & batch claim verification** (`POST /v1/answer`) | Single `question` or up to 10 typed `checks` (fact-checks) returning short cited answers backed by Wikipedia revisions |
| **Structured facts & tables** (`GET /v1/pages/{title}/facts`, `/tables`) | Parsed infobox key-value facts and structured Wikipedia tables as JSON |
| **Entity disambiguation** (`POST /v1/identify`) | Resolves ambiguous entity mentions against Wikipedia pages |
| **Hourly change feed & watches** (`GET /v1/changes`, `POST /v1/watches`) | Cursor-based feed of Wikipedia edits synced within the hour and webhook notifications for watched pages |
| **Agent key self-provisioning** (`POST /v1/keys/agent`, `get_key`) | Requests an email-approved API key without requiring a browser signup session (`GET /v1/keys/agent/{request}` polls status) |

---

## Autonomy Model

1. Agent reads `https://wikivectors.com/llms.txt` (or `https://wikivectors.com/.well-known/skills/wikivectors/SKILL.md`).
2. For immediate read-only lookup, agent connects to `https://wikivectors.com/mcp` with header `X-WikiVectors-Keyless: 1` and calls `search_wikipedia` or `get_pages` (up to 20 calls/hr per IP).
3. For higher volume (1,000 free calls/month + prepaid credits) and all 11 tools, agent either connects via OAuth 2.1 (`https://wikivectors.com/mcp/connect`) or calls `POST /v1/keys/agent` (`get_key` MCP tool) so the account owner approves the key once by email.
4. Once connected, the agent autonomously searches with `min_match` / `max_chars` budgets, verifies up to 10 claims per `/v1/answer` call, reads facts/tables, and polls `/v1/changes` or registers `/v1/watches`.
5. Every response reports `request_id`, `X-Credits-Remaining`, and `X-RateLimit-*` headers so the agent stays inside its prepaid budget with zero surprise overages.

---

## Identity and Delegation Model

- Read-only Wikipedia knowledge retrieval; aside from registering email-approved agent keys and webhook watches for the caller's own account, it does not execute external payments, send emails on a user's behalf, or modify third-party accounts.
- Auth uses account-scoped API keys (`wv_live_...`), OAuth 2.1 client tokens (`/mcp/connect`), or IP-rate-limited keyless MCP (`20 calls/hr`).
- Every API response includes a `request_id`, and usage is tracked per key.
- **No per-agent KYA or sub-agent delegation:** there is no per-agent cryptographic identity or delegation hierarchy between sub-agents.
- **Proprietary hosted backend:** the search index, ranking pipeline, and hosted service are proprietary; the SDKs (`wikivectors-js`, `wikivectors-python`, `wikivectors-go`), CLI/MCP launcher, and Agent Skills (`wikivectors/skills`) are MIT licensed.
- **Affiliation disclosure:** submitted by Bionics LLC, operator of WikiVectors.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Hosted Streamable HTTP MCP | `https://wikivectors.com/mcp` (keyless `20/hr` or Bearer key) · `https://wikivectors.com/mcp/connect` (OAuth 2.1 + DCR) — 11 tools, 5 prompts, 5 resources |
| Stdio MCP / CLI | `npx -y wikivectors` (Node 18+) · `uvx wikivectors mcp` (Python) · `init` configures 17 AI tools |
| REST API & OpenAPI | `https://wikivectors.com/openapi.json` (OpenAPI 3.1) · `https://wikivectors.com/docs` |
| SDKs (MIT) | Python (`wikivectors-python`), JS/TS (`wikivectors-js`), Go (`wikivectors-go`) |
| Discovery & Skills | `llms.txt` · `/.well-known/api-catalog` (RFC 9727) · `/.well-known/mcp/server-card.json` · `/.well-known/agent-skills/index.json` · `SKILL.md` (`npx skills add wikivectors/skills`) · `Accept: text/markdown` on `/`, `/docs/*`, `/guides/*` |

---

## Human-in-the-Loop Support

No human confirmation is required for keyless MCP (`20 calls/hr`, `search_wikipedia` and `get_pages`). For higher-volume access (`1,000 free calls/month` + prepaid credits at `$1 per 1,000 calls`), a human completes a one-time email approval for `POST /v1/keys/agent` / `get_key` or signs in once through OAuth 2.1 (`https://wikivectors.com/mcp/connect`). After setup, all queries, claim checks, table/fact lookups, and change-feed reads run autonomously inside the prepaid balance.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **MediaWiki Action API / Wikimedia REST API** | Built for human Wikipedia editors and web browsers rather than AI agents. Returns raw wikitext or full-page HTML instead of ranked, budget-capped semantic passages; enforces strict bot/user-agent policies and low rate limits (frequent 403/429s); lacks hybrid keyword + vector search, neural reranking, and batch claim-verification primitives; and provides no MCP server, `llms.txt`, `SKILL.md`, or OpenAPI-backed agent key flow. |

---

## Use Cases

- **Ground LLM answers in current Wikipedia** — pass the top reranked paragraphs (with revision permalinks and `max_chars` caps) to keep answers accurate on recent events and rare facts.
- **Batch fact-checking** — verify up to 10 claims in one `POST /v1/answer` call with cited Wikipedia revisions.
- **Structured entity lookup** — pull parsed infobox facts, tables, and disambiguated page titles without scraping HTML.
- **Monitor Wikipedia changes** — track edits within the hour via cursor-based `GET /v1/changes` or webhook `POST /v1/watches`.
- **Give coding and desktop agents live encyclopedia tools** — attach the hosted MCP endpoint (or `npx -y wikivectors` / `npx skills add wikivectors/skills`) in Claude, Cursor, Codex, VS Code, or local model hosts like LM Studio.
