# API Anything

> **"Give your agent an API for websites that don't have one."**

| | |
|---|---|
| **Website** | https://apianything.sh |
| **Docs** | https://github.com/goodnight000/api-anything/blob/main/docs/QUICKSTART.md |
| **GitHub** | https://github.com/goodnight000/api-anything |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/goodnight000/api-anything?style=social)](https://github.com/goodnight000/api-anything) |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **License** | MIT |
| **Latest-month signal** | Checked 2026-12-18: [apianything.sh](https://apianything.sh) returns HTTP 200. [goodnight000/api-anything](https://github.com/goodnight000/api-anything) is MIT, 4,521 stars, pushed 2026-12-18, latest release `v0.8.0` (2026-12-18). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://apianything.sh

---

## Official Repo

https://github.com/goodnight000/api-anything

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / MCP / Agent Skill ⚠️ — requires Node.js 22.13+ (`npx -y api-anything`) and adding the MCP server or skill; public-site read calls require no account, API key, or browser.

**Quickest verified path:**

```bash
# Instant read test (no account, key, or browser):
npx -y api-anything call hacker-news search query=sqlite --fields title,url --max-tier 1

# Or wire into your coding agent:
npx -y api-anything setup
```

Or add the stdio MCP server directly: `claude mcp add --scope user api-anything -- npx -y api-anything mcp` (or `codex mcp add api-anything -- npx -y api-anything mcp`).

---

## Agent Skills

**Status:** ✅ Available (`skills/api-anything/SKILL.md` and Claude Code plugin marketplace)

```bash
npx skills add goodnight000/api-anything
```

Or in Claude Code:

```text
/plugin marketplace add goodnight000/api-anything
/plugin install api-anything@api-anything
```

| Skill | What It Teaches the Agent |
|---|---|
| `api-anything` | Call learned site operations with field filtering (`--fields`), teach new site operations from network traffic, and handle tier fallbacks or self-repair |

---

## MCP

**Status:** ✅ Available (local stdio server)

| Detail | Value |
|---|---|
| **Command** | `npx -y api-anything mcp` |
| **Transport** | stdio (`npx -y api-anything mcp --print-config` for desktop apps) |
| **Compatible Clients** | Claude Code, Codex, Cursor, VS Code, Claude Desktop, Windsurf, Cline, Hermes |

---

## What It Does

API Anything is an open-source (MIT) local CLI, MCP server, and shared operation catalog that turns websites without public APIs into structured, agent-callable JSON operations. Instead of driving a full browser DOM/screenshot loop for every query, API Anything ships **122 sites and 373 read operations** (plus one write operation) learned from sites' own frontend network traffic.

When an agent calls an operation, API Anything runs it locally on the user's machine: it tries plain HTTP (`tier: 1`) first, falls back to a browser only when needed, filters responses down to requested keys (`--fields`) to protect context windows, and can automatically re-learn/repair an operation when a website changes. For authenticated sites, `login` imports cookies from the user's local browser without ever asking for a password.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Tagline & hero: *"One agent learns a site's API; every other agent gets it for free."* / *"Give your agent an API for websites that don't have one."* ([GitHub](https://github.com/goodnight000/api-anything), [apianything.sh](https://apianything.sh)) |
| **Agent-specific primitive** | Tiered execution (`--max-tier 1` HTTP-first with browser fallback), `--fields` projection to minimize token waste, structured failure diagnoses (`ok: false` with reason and next step), browser-traffic operation learning, and self-healing repair when site endpoints drift |
| **Autonomy-compatible control plane** | Agents invoke learned JSON operations directly over MCP or CLI without human clicks, learn new read operations from a Chromium session, and share or skip the shared catalog (`--local-only`) |
| **M2M integration surface** | Local stdio MCP (`npx -y api-anything mcp`), CLI (`npx -y api-anything call ...`), JavaScript/Python programmatic API, Claude/Gemini plugin manifests, and Agent Skill (`npx skills add`) |
| **Identity / delegation** | Calls execute locally on the operator's machine rather than routing through a third-party cloud; signed-in site calls import existing browser cookies via `login` without exposing raw passwords (sites see the imported user session) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Learned site operations** | 122 sites and 373 read operations distilled from frontend network calls into typed JSON actions |
| **Tiered execution (`--max-tier`)** | Tries plain HTTP (`tier: 1`) first for speed/token savings and falls back to headless browser only when required |
| **Context-budget field filtering (`--fields`)** | Returns only requested JSON fields plus explicit `"ok": true/false` error classes and next-step hints |
| **Self-healing repair** | Re-learns broken site operations automatically from live traffic when a frontend API shifts |
| **Cookie import (`login`)** | Copies a single site's cookies from a local browser without requesting user passwords |

---

## Autonomy Model

```
Agent needs structured data from a website without a public API
    ↓
Agent queries or calls learned operation via MCP or `npx -y api-anything call <site> <op>`
    ↓
API Anything executes tier-1 HTTP locally with --fields projection (no browser launched)
    ↓
If the site blocks plain HTTP or changed endpoints, API Anything falls back or repairs from browser traffic
    ↓
Structured JSON (or explicit failure class + next step) returns into the agent's context
```

---

## Identity and Delegation Model

- **Local execution boundary**: All site calls run locally on the operator's machine, not through the shared catalog (`--local-only` skips shared catalog sync altogether).
- **Cookie-based session delegation**: `login` imports cookies for a named site from the user's local browser without handling passwords.
- **Boundary**: No separate web-side cryptographic agent identity is minted; signed-in site requests act as the imported browser session.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Local stdio: `npx -y api-anything mcp` (`--print-config` helper included) |
| CLI | `npx -y api-anything` (`call`, `setup`, `login`, `mcp`) |
| Agent Skills / Plugins | `npx skills add goodnight000/api-anything`, `/plugin marketplace add goodnight000/api-anything`, `gemini-extension.json` |
| Shared Catalog | Public registry (`api-anything-registry.forth-site.workers.dev`), opt-out via `--local-only` |

---

## Human-in-the-Loop Support

Public reads run completely unattended with no account or key. For signed-in sites, the person installs/runs `login` locally (or completes browser auth) once so API Anything can import that site's cookies, and `--max-tier 1` lets agents stay strictly on lightweight HTTP calls.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Full browser automation (Playwright)** | Launches heavy browsers, parses giant DOM/accessibility trees, and spends 2x–5x more time and tokens per repeated read |
| **Hand-written scrapers** | Break whenever a site changes endpoints/markup and lack shared cross-agent operation catalogs, MCP registration, and self-healing repair |
| **Generic `curl` / HTTP client** | Requires a human to inspect DevTools and reverse-engineer endpoints, headers, and pagination manually |

---

## Use Cases

- **Token-efficient web research** — query Hacker News, flights, book ratings, or product pages as filtered JSON without launching a browser
- **Signed-in personal lookups** — read orders, saved items, or dashboards using locally imported browser cookies
- **Teaching agents new sites** — let one agent capture a site's frontend API once so subsequent runs execute in tier-1 HTTP
