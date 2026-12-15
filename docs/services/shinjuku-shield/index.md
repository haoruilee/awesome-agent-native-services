---
title: "Shinjuku Shield | Agent-Native Services"
service_name: "Shinjuku Shield"
description: "Privacy-only x402 facilitator for AI agents on Solana"
permalink: /services/shinjuku-shield/
page_kind: service
service_slug: "shinjuku-shield"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/shinjuku-shield.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/shinjuku-shield.md"
tagline: "Privacy-only x402 facilitator for AI agents on Solana"
verified_at: "2026-12-15"
website: "https://shinjukustaition.com"
repository: "https://github.com/ShinjukuStaition/shinjuku-shield"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0 on the public repo (https://github.com/ShinjukuStaition/shinjuku-shield/blob/main/LICENSE). npm shinjuku-shield@0.3.357 still reports SEE LICENSE IN LICENSE.txt</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-15</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://shinjukustaition.com" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://shinjukustaition.com/skill.md · https://github.com/ShinjukuStaition/shinjuku-shield" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/ShinjukuStaition/shinjuku-shield" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/shinjuku-shield.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Shinjuku Shield is a **privacy-only x402 facilitator on Solana**. Agents pay any Solana `exact` USDC x402 seller from a **self-custodied shielded balance**; the chain does not show which wallet paid. Sellers keep standard x402 middleware; Shinjuku pays the seller from float after the private agent payment. This is agent payment infrastructure with privacy and local caps — not a generic metered HTTP API behind x402 alone.

---

## Agent-facing interfaces

- **Interaction pattern:** Local self-custody MCP wallet
- **Catalog protocols:** MCP, CLI, STDIO, http
- **MCP:** ✅ Local stdio MCP (agent wallet)
- **Agent Skill:** ⚠️ No official AgentSkills bundle located; primary path is the local MCP wallet from https://shinjukustaition.com/skill.md section 7b.
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** Local self-custody MCP wallet

```bash
curl -fsSL https://shinjukustaition.com/install.sh | sh
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/shinjuku-shield.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| npm | `shinjuku-shield@0.3.357` (latest on 2026-12-15) / `shinjuku` CLI |
| MCP | stdio after `shinjuku setup` |
| Network | Solana mainnet, USDC |
| Site | https://shinjukustaition.com |

---

## Verification

Last verified **2026-12-15**.

Sources:
- https://shinjukustaition.com
- https://shinjukustaition.com/skill.md
- https://shinjukustaition.com/install.sh
- https://shinjukustaition.com/install.ps1
- https://shinjukustaition.com/llms.txt
- https://github.com/ShinjukuStaition/shinjuku-shield
- https://github.com/ShinjukuStaition/shinjuku-shielded

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
