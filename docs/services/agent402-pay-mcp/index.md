---
title: "Agent402 Pay MCP | Agent-Native Services"
service_name: "Agent402 Pay MCP"
description: "Let your AI agent pay for APIs"
permalink: /services/agent402-pay-mcp/
page_kind: service
service_slug: "agent402-pay-mcp"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/agent402-pay-mcp.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent402-pay-mcp.md"
tagline: "Let your AI agent pay for APIs"
website: "https://github.com/agent402-dev/agent402-toolkit/tree/main/packages/pay-mcp"
repository: "https://github.com/agent402-dev/agent402-toolkit"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · CLI · STDIO</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://github.com/agent402-dev/agent402-toolkit/tree/main/packages/pay-mcp" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/agent402-dev/agent402-toolkit/blob/main/packages/pay-mcp/README.md · https://github.com/agent402-dev/agent402-toolkit/blob/main/docs/getting-started.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/agent402-dev/agent402-toolkit" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent402-pay-mcp.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Agent402 Pay MCP is a spending policy that sits between an agent and HTTP 402. The agent calls `x402_quote` and `x402_fetch` itself; before anything is signed, each x402 payment request is checked against the rules the person set once: per-payment, per-day, per-recipient and payment-count caps, a domain allowlist, a trusted-recipient (`payTo`) list, allowed assets and allowed networks. If any rule fails, nothing is signed. With no configuration, every payment is refused.

Payments are signed from the agent's own small wallet on the person's machine, in USDC on Solana, or USDC on Base with an EIP-3009 authorization when Base is enabled (off by default). The server keeps a local payment log, reports spending, and verifies signed seller receipts when a seller sends them. It does not operate a facilitator, hold funds or pay on anyone's behalf.

---

## Agent-facing interfaces

- **Interaction pattern:** MCP (local stdio server on the agent machine)
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, CLI, STDIO
- **MCP:** ✅ Available
- **Agent Skill:** ✅ One skill, published by the MCP server through the MCP Skills extension (no npx skills add package)
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** MCP (local stdio server on the agent machine)

```bash
# Optional: create a dedicated payment wallet key file (prints its address; never overwrites a file)
npx -y @agent402-dev/pay-mcp init

# MCP: add to mcp_servers
"command": "npx", "args": ["-y", "@agent402-dev/pay-mcp"],
"env": { "X402_KEYPAIR_PATH": "<key file>", "X402_ALLOWED_DOMAINS": "<api.example.com>", "X402_TRUSTED_PAY_TO": "<recipient address>" }
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/agent402-pay-mcp.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP (stdio) | `x402_fetch`, `x402_quote`, `wallet_status`, `payment_history`, `spending_report`, `verify_receipt`, plus buyer-side bonded job tools |
| CLI | `npx -y @agent402-dev/pay-mcp init`, `verify-receipt`, `verify-proof --bundle <file>` |
| Payments | x402 `exact`: USDC on Solana; USDC on Base (EIP-3009) when enabled |
| npm | `@agent402-dev/pay-mcp` |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
