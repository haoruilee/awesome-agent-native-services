---
title: "Sipiteno Agent Pre-checks | Agent-Native Services"
service_name: "Sipiteno Agent Pre-checks"
description: "628 x402 tools for AI agents on Base: pay per call in USDC"
permalink: /services/sipiteno-agent-prechecks/
page_kind: service
service_slug: "sipiteno-agent-prechecks"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/sipiteno-agent-prechecks.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sipiteno-agent-prechecks.md"
tagline: "628 x402 tools for AI agents on Base: pay per call in USDC"
verified_at: "2026-12-19"
website: "https://sipiteno.com"
repository: "https://github.com/Sipi-bot/sipiteno"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · openapi · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-19</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://sipiteno.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://sipiteno.com/llms.txt and https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Sipi-bot/sipiteno" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sipiteno-agent-prechecks.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Sipiteno Agent Pre-checks are the checks an agent runs right before it pays, signs, installs, or reads. The seven pre-check primitives are `preflight`, `trust_check`, `sign_or_stop`, `tx_guard`, `package_guard`, `injection_screen`, and the free `list_tools_pricing`. Each probe is stateless, per-call, and never performs the action it checks: `preflight` reads an x402 endpoint's unpaid 402 (never pays it) and returns allow / warn / block with reasons; `tx_guard` and `sign_or_stop` decode a Base transaction or EIP-712 payload and flag unlimited approvals, Permit2/Seaport drains, and OFAC-listed addresses before anything is signed; `package_guard` catches hallucinated, imitating, or malware-flagged npm/PyPI packages before a coding agent installs them; `injection_screen` detects embedded orders in untrusted text.

The broader 629-tool catalog behind the same endpoint also includes general data and lookup utilities (SaaS unit economics, crypto and data lookups) at $0.001 to $0.50 per call; this entry centers on the pre-check primitives. Paid checks are $0.005 to $0.01 USDC on Base, not charged when the upstream source is unreachable, and free tools include `list_tools_pricing` and 20 `sign_or_stop` verdicts per wallet per UTC day.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, MCP, openapi, http
- **MCP:** ✅ Available
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `url`

## How agents onboard

```
Read https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/sipiteno-agent-prechecks.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `POST https://sipiteno.com/mcp` (Streamable HTTP, no key, 629 tools) |
| HTTP routes | Per-tool HTTP equivalents listed by `list_tools_pricing` |
| OpenAPI | https://sipiteno.com/openapi.json |
| Onboarding | https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md (⭐) |
| llms.txt | https://sipiteno.com/llms.txt |
| Catalog | https://sipiteno.com/x402-catalog |

---

## Verification

Last verified **2026-12-19**.

Sources:
- https://github.com/Sipi-bot/sipiteno

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
