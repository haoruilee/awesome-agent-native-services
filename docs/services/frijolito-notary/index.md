---
title: "Frijolito Notary | Agent-Native Services"
service_name: "Frijolito Notary"
description: "Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account"
permalink: /services/frijolito-notary/
page_kind: service
service_slug: "frijolito-notary"
category_slug: "observability-and-tracing"
category_label: "Observability & Tracing"
hero_image: "/assets/images/editorial-observability.webp"
image: "/assets/images/editorial-observability.webp"
classification: "agent-native"
dossier_path: "services/observability-and-tracing/frijolito-notary.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/frijolito-notary.md"
tagline: "Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account"
verified_at: "2026-12-16"
website: "https://frijolito.app/llms.txt"
repository: "https://github.com/slyaidevelop/frijolito-plugins"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Observability &amp; Tracing</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (frijolito-plugins)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · openapi · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-16</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://frijolito.app/llms.txt" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://frijolito.app/agents.txt" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/slyaidevelop/frijolito-plugins" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/frijolito-notary.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Frijolito Notary keeps signed receipts for a moment an agent reports: the parties, a short label, a SHA-256 hash of a document, and `witness_model`, the model or agent that described it. The OpenAPI title is "Frijolito Notary API". Document text sent instead of a hash is hashed on arrival and not stored.

Each receipt is signed with Ed25519 and ML-DSA-65 and sealed into a daily Merkle root (RFC 9162) signed with Ed25519 and SLH-DSA-SHA2-128s and timestamped in Bitcoin through OpenTimestamps. A public demo receipt, `FJ-20261015-001-fa5628a78a59`, verified on 2026-12-16 as `VALID` with `demo: true` and both notary signatures valid. Receipt ids look like `FJ-YYYYMMDD-NNN-<12 hex>`.

`FJ-` receipts are self-reported by the caller and then signed. `FJ2-` receipts were reported by an outside connector, for example a Shopify order event. The notary's own boundary, from the OpenAPI description: "A receipt proves the Frijolito notary signature and record integrity, not identity, payment, execution or all-party consent." The same description says Frijolito is a notary, not a payment rail, and that no money moves through this API. The $0.01 charge is the caller's fee to mint a receipt.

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
Read https://frijolito.app/llms.txt and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/frijolito-notary.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST | `POST https://frijolito.app/functions/notarize_moment` and `POST https://frijolito.app/functions/verify_receipt` |
| OpenAPI | https://frijolito.app/functions/notaryDescriptor?openapi=1 (OpenAPI 3.1, "Frijolito Notary API") |
| x402 | v2 `exact`, $0.01 USDC on Base, on `notarize_moment`. Notes: https://frijolito.app/pay-per-call |
| MCP | `https://frijolito.app/api/functions/frijolitoVerifyMcp` (Streamable HTTP, no sign-in) |
| Discovery | https://frijolito.app/.well-known/poppy.json |
| Agent document | https://frijolito.app/llms.txt and https://frijolito.app/agents.txt |
| Signing keys | https://frijolito.app/.well-known/frijolito-keys.json |
| Plugin | `/plugin install frijolito-receipts --marketplace slyaidevelop/frijolito-plugins` |

---

## Verification

Last verified **2026-12-16**.

Sources:
- https://frijolito.app/llms.txt
- https://frijolito.app/agents.txt
- https://frijolito.app/functions/notaryDescriptor?openapi=1
- https://frijolito.app/.well-known/poppy.json
- https://frijolito.app/api/functions/frijolitoVerifyMcp
- https://github.com/slyaidevelop/frijolito-plugins

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Collection</small><strong>← Observability &amp; Tracing</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
