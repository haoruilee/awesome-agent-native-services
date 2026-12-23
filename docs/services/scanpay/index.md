---
title: "ScanPay | Agent-Native Services"
service_name: "ScanPay"
description: "Check the code before you run it"
permalink: /services/scanpay/
page_kind: service
service_slug: "scanpay"
category_slug: "observability-and-tracing"
category_label: "Observability & Tracing"
hero_image: "/assets/images/editorial-observability.webp"
image: "/assets/images/editorial-observability.webp"
classification: "agent-native"
dossier_path: "services/observability-and-tracing/scanpay.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/scanpay.md"
tagline: "Check the code before you run it"
verified_at: "2026-12-23"
website: "https://misterio070.github.io/scanpay-landing/"
repository: "https://github.com/Misterio070/scanpay"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Observability &amp; Tracing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Public source. GitHub lists no SPDX license.</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-23</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://misterio070.github.io/scanpay-landing/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://misterio070.github.io/scanpay-landing/SKILL.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Misterio070/scanpay" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/scanpay.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

ScanPay offers deterministic static checks for authorized, sanitized Python, JavaScript, TypeScript and TSX snippets before agents execute code. Quick Screen returns a verdict and bounded findings. Full Scan adds findings and proposed changes where supported. ScanPay never runs submitted code. A clean scan can still miss risks.

Delivery Check evaluates 1–10 redacted caller observations against price limits, freshness and required fields, and compares providers for the same job. It relies on the caller’s evidence. Buyers must verify upstream delivery, accuracy, settlement and provider identity independently.

---

## Agent-facing interfaces

- **Interaction pattern:** ⚠️ Read the documentation by URL. Use remote MCP or the HTTP API with a separately authorized payer for paid requests.
- **Catalog protocols:** Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ The catalog maintainer verified an unpaid MCP initialization on 2026-12-23.
- **Agent Skill:** ✅ Published documentation.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** ⚠️ Read the documentation by URL. Use remote MCP or the HTTP API with a separately authorized payer for paid requests.

```sh
curl -i https://scanpay-ob3w.onrender.com/api/v1/scan/quick
curl -i https://scanpay-ob3w.onrender.com/api/v1/scan
curl -i https://scanpay-ob3w.onrender.com/api/v1/trust/check
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/scanpay.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST and pricing | [offers.json](https://misterio070.github.io/scanpay-landing/offers.json). Route-specific GET quote and POST requests. |
| OpenAPI | https://misterio070.github.io/scanpay-landing/scanpay.openapi.json |
| Full response schema | https://misterio070.github.io/scanpay-landing/full-response.schema.json |
| MCP | https://scanpay-ob3w.onrender.com/mcp |
| Status | https://scanpay-ob3w.onrender.com/api/v1/trust/status |
| Payment | x402 v2 exact native USDC. Base mainnet for all three offers. Quick and Full also quote Solana mainnet. Delivery Check is Base-only. |

The independent [maintainer review](https://github.com/haoruilee/awesome-agent-native-services/issues/548#issuecomment-7976631728) reports reachable documentation, health and MCP initialization. Operator checks on 2026-12-23 verified unsigned Quick at 0.02 USDC for both networks. Delivery Check availability varies. Check status before paying. See the exact route header for current terms.

---

## Verification

Last verified **2026-12-23**.

Sources:
- https://github.com/Misterio070/scanpay

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Collection</small><strong>← Observability &amp; Tracing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
