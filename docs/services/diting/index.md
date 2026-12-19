---
title: "Diting | Agent-Native Services"
service_name: "Diting"
description: "The information engine built for agents. One Rust binary, zero Chromium, zero Docker. See, read, find, act, remember"
permalink: /services/diting/
page_kind: service
service_slug: "diting"
category_slug: "browser-and-web-execution"
category_label: "Browser & Web Execution"
hero_image: "/assets/images/editorial-browser.webp"
image: "/assets/images/editorial-browser.webp"
classification: "agent-native"
dossier_path: "services/browser-and-web-execution/diting.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/diting.md"
tagline: "The information engine built for agents. One Rust binary, zero Chromium, zero Docker. See, read, find, act, remember"
verified_at: "2026-12-18"
website: "https://diting.aginx.net/"
repository: "https://github.com/yinnho/diting"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Browser &amp; Web Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · json rpc · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://diting.aginx.net/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/yinnho/diting#readme" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/yinnho/diting" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/diting.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Diting is a self-hosted, single-binary Rust + V8 headless web and information engine designed specifically for AI agent loops rather than human browsing. It executes JavaScript, DOM, CSS, layout, CPU screenshots, storage, and multi-Isolate Workers without bundling Chromium or Node.js.

Agents interact through a local HTTP API, a built-in 15-tool stdio MCP server (`diting mcp`), Firecrawl v1/v2-compatible scrape/search/map routes, or Playwright/Puppeteer over CDP on the same port. Pages are returned as token-budgeted Markdown with numbered citations and RAG chunks, or navigated interactively via indexed `ref=eN` snapshots, native W3C WebMCP tools, and record-once/replay-at-zero-LLM-tokens JSON Flows.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐ + MCP (stdio) + HTTP / CDP daemon
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, json rpc, STDIO, http, API
- **MCP:** ✅ Available (built into the diting binary, zero Node.js; published to the Official MCP Registry as io.github.yinnho/diting)
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐ + MCP (stdio) + HTTP / CDP daemon

```text
Read https://raw.githubusercontent.com/yinnho/diting/main/llms-install.md and https://raw.githubusercontent.com/yinnho/diting/main/SKILL.md and follow the instructions
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/diting.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| **MCP (stdio)** | `diting mcp` — 15 built-in JSON-RPC 2.0 tools, zero Node.js |
| **HTTP API** | `/fetch`, `/search`, `/eval`, `/screenshot`, `/session/*`, `/flow/run`, `/import/curl`, `/doctor` |
| **Firecrawl-compatible routes** | `/v1/scrape`, `/v1/search`, `/v1/map` (and `/v2/*`) for Firecrawl-style clients |
| **CDP** | `chromium.connectOverCDP("http://127.0.0.1:8089")` for Playwright and Puppeteer scripts |
| **WebMCP** | Native `document.modelContext` and `<form toolname>` tool execution |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://github.com/yinnho/diting/releases/tag/v0.16.4
- https://diting.aginx.net/
- https://github.com/yinnho/diting

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Collection</small><strong>← Browser &amp; Web Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
