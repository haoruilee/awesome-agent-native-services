---
title: "RustXNG | Agent-Native Services"
service_name: "RustXNG"
description: "Fast, self-hosted metasearch and web extraction infrastructure for humans and AI agents, written in Rust"
permalink: /services/rustxng/
page_kind: service
service_slug: "rustxng"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/rustxng.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/rustxng.md"
tagline: "Fast, self-hosted metasearch and web extraction infrastructure for humans and AI agents, written in Rust"
verified_at: "2026-12-18"
website: "https://github.com/RustXNG/RustXNG"
repository: "https://github.com/RustXNG/RustXNG"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">AGPL-3.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Optional</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/RustXNG/RustXNG" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/RustXNG/RustXNG#http-api-and-mcp" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/RustXNG/RustXNG" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/rustxng.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

RustXNG is a single-binary AGPL-3.0 metasearch and web grounding engine written in Rust, inspired by SearXNG and built for AI agents as well as human operators. It merges ranked results from multiple upstream search providers (configured via `--profile`), supports an optional local Tantivy index (with crawl and Wikipedia dump import for zero-external-network search), and converts pages into clean Markdown, links, JSON-LD, definition lists, and tables via `/scrape`, `/crawl`, `/map`, and `/extract`.

For agent workflows, RustXNG ships a read-only MCP server over both stdio (`rustxng mcp`) and Streamable HTTP (`POST /mcp`) with exact tokenizer-aware `max_payload_tokens` payload budgeting, query-narrowed passage retrieval (`read_page`), `explain=1` ranking breakdowns, and strict fetch guardrails (loopback default binding, RFC 9309 `robots.txt` enforcement, and public-IP checks on every fetch and redirect).

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / Self-hosted MCP ⚠️ — requires installing the rustxng binary or running its Docker container locally/on a server.
- **Catalog protocols:** MCP, CLI, STDIO, http, API
- **MCP:** ✅ Available (built-in stdio and optional Streamable HTTP)
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** CLI / Self-hosted MCP ⚠️ — requires installing the rustxng binary or running its Docker container locally/on a server.

```bash
cargo install rustxng --locked
# or Docker:
docker run --rm -p 127.0.0.1:29483:29483 -e SEARXNG_PORT=29483 ghcr.io/rustxng/rustxng:0.70.1 --bind 0.0.0.0 --port 29483
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/rustxng.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `rustxng mcp` (stdio) and `POST /mcp` (Streamable HTTP with `auth_token` and `max_payload_tokens`) |
| HTTP API | `/search`, `/scrape`, `/crawl`, `/map`, `/extract`, `/healthz`, `/readyz`, `/stats`, `/metrics` |
| CLI | `rustxng` (`--bind`, `--port`, `--profile`, `--check-config`, `--check-engines`, `mcp`) |
| Container | `ghcr.io/rustxng/rustxng:0.70.1` (AMD64 / ARM64) |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://github.com/RustXNG/RustXNG

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
