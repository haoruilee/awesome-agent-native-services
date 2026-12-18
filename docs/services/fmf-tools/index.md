---
title: "FMF Tools | Agent-Native Services"
service_name: "FMF Tools"
description: "Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily"
permalink: /services/fmf-tools/
page_kind: service
service_slug: "fmf-tools"
category_slug: "tool-access-and-integration"
category_label: "Tool Access & Integration"
hero_image: "/assets/images/editorial-tools.webp"
image: "/assets/images/editorial-tools.webp"
classification: "agent-native"
dossier_path: "services/tool-access-and-integration/fmf-tools.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fmf-tools.md"
tagline: "Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily"
verified_at: "2026-12-07"
website: "https://tools.fmf-x402.workers.dev"
repository: "https://github.com/GeminiGeorge22/fmf-tools"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Tool Access &amp; Integration</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-07</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://tools.fmf-x402.workers.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://tools.fmf-x402.workers.dev/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/GeminiGeorge22/fmf-tools" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fmf-tools.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

FMF Tools runs the FMF Tools Directory, a catalog of remote MCP servers and pay-per-call agent APIs that is re-tested daily; anything that fails is delisted. An agent can search the catalog, ask for a live-tested tool for a task, compare listings, and get an install snippet for its client, over MCP, REST or `llms.txt`.

FMF Tools also sells its own pay-per-call APIs: DNS, RDAP/WHOIS, SSL and domain checks, embeddings and other text tools, weather and SEC EDGAR-compatible routes, and checkers that tell an agent whether a write, webhook or payment actually landed. On 2026-12-07 the directory's summary listed 123 of its own listings (`listings.ours_listed`), and the paid hosts' `/.well-known/x402` and OpenAPI files listed 319 paid route URLs. Paid routes take x402 (USDC on Base, `eip155:8453`); most also accept MPP (Tempo). The same day, live 402 challenges and the route discovery files priced 212 of those routes at $0.00125 per call; the others are priced per route, from $0.001 upward. Each route's price is in its 402 challenge. No account and no API key. Invalid input is not charged.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐

```
Read https://tools.fmf-x402.workers.dev/llms.txt and follow the instructions
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fmf-tools.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL Onboarding | `Read https://tools.fmf-x402.workers.dev/llms.txt and follow the instructions` |
| MCP | `https://tools.fmf-x402.workers.dev/mcp` (Streamable HTTP) |
| REST API | `https://tools.fmf-x402.workers.dev/api/search`, `/api/best`, `/api/tool/{id}.json`, `/api/summary.json` |
| OpenAPI | https://tools.fmf-x402.workers.dev/openapi.json (paid hosts publish their own `/openapi.json`) |
| Payments | x402 v2, USDC on Base (`eip155:8453`); MPP on Tempo on most paid routes |
| Agent Skills | `npx skills add GeminiGeorge22/fmf-tools --skill fmf-read` (also `fmf-pick`, `fmf-domain-report`, `fmf-package-check`) |

---

## Verification

Last verified **2026-12-07**.

Sources:
- https://tools.fmf-x402.workers.dev
- https://tools.fmf-x402.workers.dev/llms.txt
- https://tools.fmf-x402.workers.dev/docs
- https://tools.fmf-x402.workers.dev/openapi.json
- https://mpp-tools.fmf-x402.workers.dev/mpp/dns/lookup

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Collection</small><strong>← Tool Access &amp; Integration</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
