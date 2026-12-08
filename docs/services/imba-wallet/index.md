---
title: "IMBA Wallet (Agent API & MCP) | Agent-Native Services"
service_name: "IMBA Wallet (Agent API & MCP)"
description: "IMBA Agent API: prepaid USDT catalog for autonomous agents"
permalink: /services/imba-wallet/
page_kind: service
service_slug: "imba-wallet"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/imba-wallet.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/imba-wallet.md"
tagline: "IMBA Agent API: prepaid USDT catalog for autonomous agents"
verified_at: "2026-12-08"
website: "https://imbawallet.com/"
repository: "https://github.com/IMBAwallet/agent-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (IMBAwallet/agent-mcp, @imba_wallet/agent-mcp-docs, @imba_wallet/agent-mcp); hosted wallet/issuing backend is proprietary (Asha Wallet LLC)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-08</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://imbawallet.com/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://api-docs.imbawallet.com/agent" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/IMBAwallet/agent-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/imba-wallet.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

IMBA Wallet Agent API & MCP provides isolated, prepaid USDT spending wallets designed for autonomous AI agents to purchase real-world digital goods and payment instruments without exposing a human's bank account or an unconstrained crypto hot wallet.

The surface is split into two distinct MCP servers and an OpenAPI 3.0.3 REST contract: a keyless read-only documentation and catalog server (`https://imbawallet.com/mcp/docs`) for zero-credential discovery, and an Ed25519-signed prepaid spend server (`https://imbawallet.com/mcp/spend`) for issuing virtual Visa/Mastercard cards, purchasing travel eSIM data plans across 150+ countries, and buying digital gift cards from a catalog of ~20,000 brands. Crucially, the agent API exposes **zero crypto-withdrawal or on-chain transfer endpoints**, strictly bounding blast radius to the prepaid catalog budget allocated by the operator.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⭐ — permissionless Ed25519 agent self-registration.
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, openapi, http, API
- **MCP:** ✅ Available — keyless docs server + Ed25519-authenticated spend server
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⭐ — permissionless Ed25519 agent self-registration.

```
Read https://imbawallet.com/llms-agent.txt and follow the instructions
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/imba-wallet.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL Onboarding | `https://imbawallet.com/llms-agent.txt` (⭐ permissionless Ed25519 registration) and `https://imbawallet.com/.well-known/imba-agent.json` |
| Hosted MCP (Docs) | `https://imbawallet.com/mcp/docs` — Streamable HTTP, keyless (`com.imbawallet/agent-docs` 0.1.5) |
| Hosted MCP (Spend) | `https://imbawallet.com/mcp/spend` — Streamable HTTP, Ed25519 signed (`com.imbawallet/agent` 0.1.5) |
| Local MCP / Packages | `npx -y @imba_wallet/agent-mcp-docs@0.1.5`, `@imba_wallet/agent-mcp` (`0.1.4`), Docker images in `IMBAwallet/agent-mcp` |
| REST / OpenAPI | OpenAPI 3.0.3 at `https://imbawallet.com/openapi/agent.json`; docs at `https://api-docs.imbawallet.com/agent` |
| Agent Skills | `npx skills add IMBAwallet/agent-mcp --skill imba-agent` and `/plugin marketplace add IMBAwallet/agent-mcp` |

---

## Verification

Last verified **2026-12-08**.

Sources:
- https://imbawallet.com/llms-agent.txt
- https://imbawallet.com/openapi/agent.json
- https://imbawallet.com/.well-known/imba-agent.json
- https://api-docs.imbawallet.com/agent
- https://imbawallet.com/mcp/docs
- https://imbawallet.com/mcp/spend

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
