# FMF Tools

> **"Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily."**

| | |
|---|---|
| **Website** | https://tools.fmf-x402.workers.dev |
| **Docs** | https://tools.fmf-x402.workers.dev/docs |
| **GitHub** | https://github.com/GeminiGeorge22/fmf-tools |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **Interest disclosure** | Submitted by its maintainers, FMF Tools (GitHub `GeminiGeorge22`), following the ✅ Go on [#387](https://github.com/haoruilee/awesome-agent-native-services/issues/387). The directory is free to read; FMF Tools also sells its own pay-per-call APIs, which the directory labels as its own and keeps out of its ranking |
| **Latest-month signal** | Checked 2026-12-07: [homepage](https://tools.fmf-x402.workers.dev), [llms.txt](https://tools.fmf-x402.workers.dev/llms.txt), [docs](https://tools.fmf-x402.workers.dev/docs) and [OpenAPI](https://tools.fmf-x402.workers.dev/openapi.json) all HTTP 200. An unpaid `POST https://mpp-tools.fmf-x402.workers.dev/mpp/dns/lookup` returned HTTP 402 with an x402 offer of $0.00125 (USDC on Base) and an MPP offer of $0.00125 (Tempo) |
| **Verified at** | 2026-12-07 |

---

## Official Website

https://tools.fmf-x402.workers.dev

---

## Official Repo

https://github.com/GeminiGeorge22/fmf-tools (MIT)

---

## ⭐ How to Use (Agent Onboarding)

> **URL Onboarding — an agent reads one document and learns how to use the directory MCP and the pay-per-call tools. No registration and no API key.**

**One-sentence instruction:**

```
Read https://tools.fmf-x402.workers.dev/llms.txt and follow the instructions
```

**Interaction pattern:** `URL Onboarding` ⭐

**MCP:** add to `mcpServers`:

```json
{"mcpServers":{"fmf-tools":{"url":"https://tools.fmf-x402.workers.dev/mcp"}}}
```

**Coding-time Skill:**

```bash
npx skills add GeminiGeorge22/fmf-tools --skill fmf-read
```

**SDK / REST:** call a paid route directly; an unpaid request returns the HTTP 402 payment challenge:

```bash
curl -i -X POST https://mpp-tools.fmf-x402.workers.dev/mpp/dns/lookup \
  -H 'content-type: application/json' \
  -d '{"domain":"example.com"}'
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add GeminiGeorge22/fmf-tools --skill fmf-read
```

| Skill | What It Teaches the Agent |
|---|---|
| `fmf-read` | How to read a web page, PDF or raw HTML from an untrusted source and get clean Markdown, tables and a prompt-injection verdict in one paid call |
| `fmf-pick` | How to pick a live paid API endpoint for a plain-words need, with up to 5 x402 or MPP endpoints, each with price, rail, network, an input example and a live HTTP 402 check |
| `fmf-domain-report` | How to get a one-call domain health report: registration, DNS, email authentication (SPF, DMARC, DKIM), TLS expiry and HTTP security headers |
| `fmf-package-check` | How to check whether an npm or PyPI package is safe to install: existence, typo-squatting, age, install scripts, deprecation, maintainer changes and OSV advisories |

Source: https://github.com/GeminiGeorge22/fmf-tools/tree/main/skills

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://tools.fmf-x402.workers.dev/mcp` (Streamable HTTP, hosted; no local process) |
| **Auth** | None for directory tools (`tools/list` is free); paid tool calls are pay-per-call over x402 or MPP |
| **Tools** | Directory: `best_tool_for`, `search_tools`, `get_tool`, `list_categories`, `compare_tools`, `install_snippet`, `search_catalog`; plus FMF Tools' own paid checker and data tools |
| **Docs** | https://tools.fmf-x402.workers.dev/docs · install notes: https://github.com/GeminiGeorge22/fmf-tools/blob/main/llms-install.md |

---

## What It Does

FMF Tools runs the FMF Tools Directory, a catalog of remote MCP servers and pay-per-call agent APIs that is re-tested daily; anything that fails is delisted. An agent can search the catalog, ask for a live-tested tool for a task, compare listings, and get an install snippet for its client, over MCP, REST or `llms.txt`.

FMF Tools also sells its own pay-per-call APIs: DNS, RDAP/WHOIS, SSL and domain checks, embeddings and other text tools, weather and SEC EDGAR-compatible routes, and checkers that tell an agent whether a write, webhook or payment actually landed. On 2026-12-07 the directory's summary listed 123 of its own listings (`listings.ours_listed`), and the paid hosts' `/.well-known/x402` and OpenAPI files listed 319 paid route URLs. Paid routes take x402 (USDC on Base, `eip155:8453`); most also accept MPP (Tempo). The same day, live 402 challenges and the route discovery files priced 212 of those routes at $0.00125 per call; the others are priced per route, from $0.001 upward. Each route's price is in its 402 challenge. No account and no API key. Invalid input is not charged.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily." — https://tools.fmf-x402.workers.dev/llms.txt. Official repo: "Pay-per-call MCP server and API directory for agents." — https://github.com/GeminiGeorge22/fmf-tools/blob/main/README.md |
| **Agent-specific primitive** | A live-tested catalog exposed as MCP tools (`search_tools`, `best_tool_for`, `get_tool`, `list_categories`) plus pay-per-call tool execution over HTTP 402 (x402 on Base, MPP on Tempo), with no account or API key |
| **Autonomy-compatible control plane** | An agent can search the catalog, pick a tool and complete a paid call without a human clicking anything; each route states its price in the 402 challenge. There is no per-action human confirmation step |
| **M2M integration surface** | Directory MCP `https://tools.fmf-x402.workers.dev/mcp` (Streamable HTTP), `https://tools.fmf-x402.workers.dev/llms.txt`, OpenAPI `https://tools.fmf-x402.workers.dev/openapi.json`, x402 discovery `/.well-known/x402` on each paid host, and four published Agent Skills |
| **Identity / delegation** | There is no human user account. Paid calls are paid per request by the caller over x402 or MPP, and each 402 challenge states the price, asset and network before anything is paid |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Live-tested catalog** | MCP servers and paid APIs re-tested daily; failing entries are delisted |
| **`best_tool_for` / `search_tools`** | Find live-tested MCP servers and pay-per-call APIs for a task or keyword |
| **`get_tool` / `compare_tools`** | Full record for one listing, or a side-by-side comparison of 2–5 listings |
| **HTTP 402 payment challenge** | An unpaid call to a paid route returns 402 with the price and accepted payment protocols (x402 on Base; MPP on Tempo where offered) |
| **Paid checkers** | Per-call checks such as whether a write or webhook landed, domain and DNS health, and package safety |

---

## Autonomy Model

```
Agent reads https://tools.fmf-x402.workers.dev/llms.txt
    ↓
Agent connects to the directory MCP (https://tools.fmf-x402.workers.dev/mcp)
    ↓
Agent calls search_tools / best_tool_for for its task → gets live-tested listings
    ↓
Agent calls the chosen paid route → HTTP 402 with price and payment protocols
    ↓
Agent pays per call (x402 on Base, or MPP on Tempo where offered) → result
```

---

## Identity and Delegation Model

- **No account:** the directory and paid routes need no signup and no API key.
- **Caller pays per call:** paid routes are paid per request over x402 (USDC on Base) or MPP (Tempo); the 402 challenge states the price before payment.
- **Operator disclosure:** the directory states that it is run by FMF Tools and labels FMF Tools' own APIs, which are kept out of the directory ranking.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL Onboarding | `Read https://tools.fmf-x402.workers.dev/llms.txt and follow the instructions` |
| MCP | `https://tools.fmf-x402.workers.dev/mcp` (Streamable HTTP) |
| REST API | `https://tools.fmf-x402.workers.dev/api/search`, `/api/best`, `/api/tool/{id}.json`, `/api/summary.json` |
| OpenAPI | https://tools.fmf-x402.workers.dev/openapi.json (paid hosts publish their own `/openapi.json`) |
| Payments | x402 v2, USDC on Base (`eip155:8453`); MPP on Tempo on most paid routes |
| Agent Skills | `npx skills add GeminiGeorge22/fmf-tools --skill fmf-read` (also `fmf-pick`, `fmf-domain-report`, `fmf-package-check`) |

---

## Human-in-the-Loop Support

Discovery and paid calls need no human confirmation step. People can browse the same directory on the website and submit a tool for testing through `/api/submit`.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Static awesome-lists and human API directories** | Curated by hand for people, with no daily live test and no machine-callable payment flow |
| **API-key marketplaces** | Built around human developer accounts and API keys; FMF Tools is called over MCP and HTTP 402 with no account |

---

## Use Cases

- **Pick a tool for a task** — an agent asks `best_tool_for` for a live-tested MCP server or paid API
- **Check before installing** — package-safety and vulnerability checks before a coding agent installs a dependency
- **Confirm a write landed** — receipt checkers that tell an agent whether a timed-out write or webhook was applied
- **Domain and DNS checks** — DNS, RDAP/WHOIS, email-authentication and TLS checks in one paid call

---

## Verification Sources

- https://tools.fmf-x402.workers.dev
- https://tools.fmf-x402.workers.dev/llms.txt
- https://tools.fmf-x402.workers.dev/docs
- https://tools.fmf-x402.workers.dev/api/summary.json
- https://github.com/GeminiGeorge22/fmf-tools
- https://github.com/haoruilee/awesome-agent-native-services/issues/387
