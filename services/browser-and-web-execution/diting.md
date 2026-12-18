# Diting

> **"The information engine built for agents. One Rust binary, zero Chromium, zero Docker. See, read, find, act, remember."**

| | |
|---|---|
| **Website** | https://diting.aginx.net/ |
| **Docs** | https://github.com/yinnho/diting#readme |
| **GitHub** | https://github.com/yinnho/diting |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/yinnho/diting?style=social)](https://github.com/yinnho/diting) |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |
| **License** | [Apache-2.0](https://github.com/yinnho/diting/blob/main/LICENSE) |
| **Verified at** | 2026-12-18 |
| **URL onboarding** | ⭐ `Read https://raw.githubusercontent.com/yinnho/diting/main/llms-install.md and https://raw.githubusercontent.com/yinnho/diting/main/SKILL.md and follow the instructions` |
| **Disclosure** | yinnho, the author and maintainer of Diting, proposed this entry in [#492](https://github.com/haoruilee/awesome-agent-native-services/issues/492). Diting is open-source Apache-2.0 with no paid tier or hosted offering. |
| **Latest-month signal** | [Diting v0.16.4](https://github.com/yinnho/diting/releases/tag/v0.16.4) published 2026-12-18 (5-platform prebuilt binaries, built-in 15-tool stdio MCP server, Apache-2.0). Official site [diting.aginx.net](https://diting.aginx.net/) and [GitHub repository](https://github.com/yinnho/diting) return HTTP 200. |

---

## Official Website

https://diting.aginx.net/

---

## Official Repo

https://github.com/yinnho/diting

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** `URL Onboarding` ⭐ + `MCP (stdio)` + `HTTP / CDP daemon`

**One-sentence instruction:**

```text
Read https://raw.githubusercontent.com/yinnho/diting/main/llms-install.md and https://raw.githubusercontent.com/yinnho/diting/main/SKILL.md and follow the instructions
```

The install guide and `SKILL.md` cover local installation with no account, API key, or sign-in:

```bash
# macOS / Linux (Homebrew)
brew install yinnho/tap/diting

# Or install script (macOS / Linux / Windows prebuilt archives)
curl -fsSL https://diting.aginx.net/install.sh | sh

# Verify compiled capabilities and runtime health
diting doctor

# Start the local HTTP + CDP + Firecrawl-compatible + WebMCP daemon
DITING_BIND=127.0.0.1:8089 diting

# Or run the built-in 15-tool stdio MCP server directly (zero Node.js)
diting mcp
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add yinnho/diting
```

| Skill | Source | What It Teaches the Agent |
|---|---|---|
| [diting](https://github.com/yinnho/diting/blob/main/SKILL.md) | `SKILL.md` in repo root | Route selection across `/fetch`, `/search`, `/v1/map`, `ref=eN` session snapshots and actions, zero-token Flow record/replay, and prompt-injection/SSRF boundaries |

---

## MCP

**Status:** ✅ Available (built into the `diting` binary, zero Node.js; published to the Official MCP Registry as `io.github.yinnho/diting`)

| Detail | Value |
|---|---|
| **Config / Repo** | [`.mcp.json`](https://github.com/yinnho/diting/blob/main/.mcp.json) / [GitHub README](https://github.com/yinnho/diting#readme) |
| **Transport** | stdio (JSON-RPC 2.0) |
| **Invocation** | `diting mcp` |
| **Tools** | 15 built-in tools covering page fetch (Markdown / citations / RAG chunks), 21-engine meta-search, site mapping, indexed session snapshots/actions, flow replay, screenshots, and WebMCP tool discovery/invocation |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, Codex, Windsurf, and any MCP host supporting local stdio servers |

```json
{
  "mcpServers": {
    "diting": {
      "command": "diting",
      "args": ["mcp"]
    }
  }
}
```

---

## What It Does

Diting is a self-hosted, single-binary Rust + V8 headless web and information engine designed specifically for AI agent loops rather than human browsing. It executes JavaScript, DOM, CSS, layout, CPU screenshots, storage, and multi-Isolate Workers without bundling Chromium or Node.js.

Agents interact through a local HTTP API, a built-in 15-tool stdio MCP server (`diting mcp`), Firecrawl v1/v2-compatible scrape/search/map routes, or Playwright/Puppeteer over CDP on the same port. Pages are returned as token-budgeted Markdown with numbered citations and RAG chunks, or navigated interactively via indexed `ref=eN` snapshots, native W3C WebMCP tools, and record-once/replay-at-zero-LLM-tokens JSON Flows.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Both [diting.aginx.net](https://diting.aginx.net/) and [github.com/yinnho/diting](https://github.com/yinnho/diting) position Diting as *"The information engine built for agents"* with no human browser window, address bar, or bookmarks. |
| **Agent-specific primitive** | Indexed `ref=eN` accessibility/DOM snapshots returning post-action text deltas, numbered-citation Markdown and heading-aware RAG chunks, zero-token record-and-replay Flows, native WebMCP (`document.modelContext` and declarative `<form toolname>`), and per-fetch execution receipts. |
| **Autonomy-compatible control plane** | Agents run fetch, meta-search, multi-step session actions, and Flow replay unattended through HTTP, MCP, or CDP; built-in SSRF protection, timeouts, and explicit failure receipts bound operation. |
| **M2M integration surface** | Local HTTP API, built-in 15-tool stdio MCP server (`diting mcp`), Firecrawl v1/v2-compatible endpoints, CDP server, and CLI from one binary. |
| **Identity / delegation** | Isolated browser sessions and named account cookie jars separate per-task state, with `POST /import/curl` for explicit human-to-agent session handoff. This is a local deployment boundary: Diting does not claim multi-tenant cloud accounts or a hosted credential vault, so operators enforce process and host isolation. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Ref-based snapshots & actions** | `GET /session/{id}/snapshot` emits compact `ref=eN` handles; `/click` and `/input` act on refs and return post-action text deltas |
| **Citation Markdown & RAG chunks** | `POST /fetch` supports `format: "citations"`, heading-aware `chunks`, structured HTML `tables`, and `exclude_selectors` |
| **Zero-token Flows** | Export recorded session actions (`GET /session/{id}/export`) and replay them server-side (`POST /flow/run`) without LLM token calls |
| **Native WebMCP** | Discovers and invokes page-declared `navigator.modelContext` / `<form toolname>` tools directly, including via CDP |
| **21-engine meta-search & site map** | Aggregated search (`POST /search`) across 7 categories and sitemap/BFS discovery (`/v1/map`) |
| **Execution receipts & verdicts** | Structured per-response metadata (redirect trail, content SHA-256, `/session/{id}/verdict`) and failure screenshots |

---

## Autonomy Model

```text
Agent installs Diting locally (or host starts `diting` / `diting mcp`)
    ↓
Agent fetches citation Markdown, runs meta-search, or creates an isolated session
    ↓
Agent inspects `ref=eN` snapshot or WebMCP tools and executes click/input/eval steps
    ↓
Repeated multi-step workflows are exported as JSON Flows and replayed with zero LLM tokens
    ↓
Session closes and releases context memory — no human browser window required
```

---

## Identity and Delegation Model

- **Session and account isolation:** Separate sessions and named account cookie stores isolate cookies, `localStorage`, and `IndexedDB` per workflow. Each pooled V8 context keeps its own `globalThis`, `document`, storage, and `v8::MicrotaskQueue`.
- **Explicit human handoff:** When a task requires human sign-in, `POST /import/curl` transfers an existing authenticated browser session into a Diting session ID without storing plaintext passwords in prompts.
- **Local security boundary:** Built-in SSRF checks block private/link-local targets by default, and every Flow failure returns the failing step, URL, reason, and screenshot. As a local single-binary engine, Diting delegates through OS process and filesystem ownership rather than a hosted multi-tenant IAM service.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP (stdio)** | `diting mcp` — 15 built-in JSON-RPC 2.0 tools, zero Node.js |
| **HTTP API** | `/fetch`, `/search`, `/eval`, `/screenshot`, `/session/*`, `/flow/run`, `/import/curl`, `/doctor` |
| **Firecrawl-compatible routes** | `/v1/scrape`, `/v1/search`, `/v1/map` (and `/v2/*`) for Firecrawl-style clients |
| **CDP** | `chromium.connectOverCDP("http://127.0.0.1:8089")` for Playwright and Puppeteer scripts |
| **WebMCP** | Native `document.modelContext` and `<form toolname>` tool execution |

---

## Human-in-the-Loop Support

Core fetch, search, session, and Flow loops run headlessly without a human in the loop. When human intervention is needed (such as signing in to a site or inspecting a failing step), operators can hand over a session via `POST /import/curl`, inspect live session views/screenshots, or gate high-risk actions in the calling agent harness.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Headless Chrome / Chromium** | Built as a human desktop browser repurposed for QA automation; ships a large multi-process browser bundle and lacks native citation Markdown, `ref=eN` action deltas, zero-token Flow replay, or built-in WebMCP. |
| **Plain HTTP / `curl` scrapers** | Cannot execute modern JavaScript SPAs, browser storage, Workers, or multi-step interactive sessions. |
| **Hosted-only scraping APIs** | Require vendor accounts, API keys, and sending cookies/session state to third-party infrastructure rather than running locally from one Apache-2.0 binary. |

---

## Use Cases

- **Coding & research agents** — fetch JS-rendered docs as numbered-citation Markdown/RAG chunks or search across 21 engines via `diting mcp`
- **Multi-step authenticated workflows** — drive persistent sessions using `ref=eN` snapshots and compile repeated tasks into zero-token Flows
- **Self-hosted Firecrawl / CDP replacement** — run local scrape/search/map endpoints and Playwright CDP scripts without Chromium or Docker
- **High-density local agent fleets** — run multiple isolated V8 sessions inside one Rust binary with explicit context pooling controls (`DITING_CONTEXTS_PER_ISOLATE`)
