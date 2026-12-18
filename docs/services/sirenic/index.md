---
title: "Sirenic | Agent-Native Services"
service_name: "Sirenic"
description: "Check a European company in one call, against the official registers"
permalink: /services/sirenic/
page_kind: service
service_slug: "sirenic"
category_slug: "search-and-web-intelligence"
category_label: "Search & Web Intelligence"
hero_image: "/assets/images/editorial-search.webp"
image: "/assets/images/editorial-search.webp"
classification: "agent-native"
dossier_path: "services/search-and-web-intelligence/sirenic.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sirenic.md"
tagline: "Check a European company in one call, against the official registers"
verified_at: "2026-12-17"
website: "https://api.sirenic.eu/en"
repository: "https://github.com/sirenic-eu/sirenic-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Search &amp; Web Intelligence</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (local MCP server sirenic-eu/sirenic-mcp); the hosted API is not open source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · A2A · openapi · json rpc · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-17</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://api.sirenic.eu/en" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://api.sirenic.eu/llms.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/sirenic-eu/sirenic-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sirenic.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Sirenic serves official company data for France and Europe: registry identity, officers, filed annual accounts, legal notices (BODACC), court decisions, default-risk scores, KYB files, sanctions screening, VAT and IBAN checks, and prospect lists. France is covered in depth from INSEE Sirene, INPI RNE and BODACC; European search and profiles come from national registers, with large groups worldwide through LEI/GLEIF.

Every call is paid on its own, over x402 in USDC or EURC on Base, or with an API key and prepaid credits at the same prices. A non-2xx response is never charged. Paid JSON responses are signed (Ed25519, `X-Sirenic-Signature`) and carry per-block `provenance` (register, licence, as-of date) and a `citation` line that the agent is asked to quote verbatim.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, A2A, openapi, json rpc, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐

```
Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/search-and-web-intelligence/sirenic.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | `GET https://api.sirenic.eu/v1/...` |
| OpenAPI | https://api.sirenic.eu/openapi.json (OpenAPI 3.1.0) |
| x402 | v2 `exact`, USDC or EURC on Base (`eip155:8453`); manifest https://api.sirenic.eu/.well-known/x402.json |
| Remote MCP | https://api.sirenic.eu/mcp (Streamable HTTP) |
| Local MCP | `npx -y sirenic-mcp` |
| A2A | https://api.sirenic.eu/a2a (JSON-RPC, a2a-x402 extension) |
| Agent documents | https://api.sirenic.eu/auth.md, https://api.sirenic.eu/llms.txt, https://api.sirenic.eu/llms-full.txt |
| Agent Skills | https://api.sirenic.eu/.well-known/agent-skills/sirenic-company-data/SKILL.md |

---

## Verification

Last verified **2026-12-17**.

Sources:
- https://api.sirenic.eu/en
- https://api.sirenic.eu/auth.md
- https://api.sirenic.eu/llms.txt
- https://api.sirenic.eu/openapi.json
- https://api.sirenic.eu/.well-known/x402.json
- https://api.sirenic.eu/.well-known/agent-card.json
- https://api.sirenic.eu/.well-known/agent-skills/index.json
- https://api.sirenic.eu/mcp
- https://github.com/sirenic-eu/sirenic-mcp

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Collection</small><strong>← Search &amp; Web Intelligence</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
