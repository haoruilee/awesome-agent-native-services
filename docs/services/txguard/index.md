---
title: "TxGuard | Agent-Native Services"
service_name: "TxGuard"
description: "Know what a transaction or token will do before your agent signs"
permalink: /services/txguard/
page_kind: service
service_slug: "txguard"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/txguard.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/txguard.md"
tagline: "Know what a transaction or token will do before your agent signs"
verified_at: "2026-12-26"
website: "https://txguard.aiutino-sfida.workers.dev"
repository: "https://github.com/idioma/txguard"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · SDK · A2A · openapi · json rpc · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-26</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://txguard.aiutino-sfida.workers.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://txguard.aiutino-sfida.workers.dev/skill.md, https://txguard.aiutino-sfida.workers.dev/llms.txt, https://txguard.aiutino-sfida.workers.dev/docs, OpenAPI at https://txguard.aiutino-sfida.workers.dev/openapi.json, pricing at https://txguard.aiutino-sfida.workers.dev/v1/pricing" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/idioma/txguard" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/txguard.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

TxGuard is a pre-sign check for AI agents that hold wallets. Before an agent signs or broadcasts a transaction, token approval, swap or EIP-712 signature, it sends the unsigned payload to TxGuard. TxGuard simulates it on live chain state and returns `ALLOW`, `WARN` or `BLOCK` with a `riskScore` (0-100), machine-readable `reasonCodes` and an EIP-191 attestation that anyone can check at https://txguard.aiutino-sfida.workers.dev/verify. Checks cover transaction simulation, token honeypot and tax screening (buy and sell-back simulation), address/contract inspection, EIP-712 typed data, x402 payment authorizations, and wallet or bundle policy guards.

Supported chains listed by the service: Base, Ethereum, Arbitrum, Optimism, Polygon, BSC, Avalanche, Gnosis, Linea, Unichain, Scroll, zkSync and Solana (12 EVM chains + Solana).

The verdict checks are free. Optional paid forensic reports add asset changes, approval details, sell-back tests, decoded calls and remediation calldata. They are paid per call in USDC on Base (`eip155:8453`) over x402 (v1 `X-PAYMENT` or v2 `PAYMENT-SIGNATURE`), priced from 0.005 to 0.05 USDC; a prepaid Credit Pass (`POST /v1/credit-pass`, 1.00 USDC for 150 credits, 90-day validity) can be used instead via `X-TxGuard-Key`. The service states that payment is settled only after the report is produced and that failed checks are not charged.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, SDK, A2A, openapi, json rpc, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

```
Read https://txguard.aiutino-sfida.workers.dev/skill.md and follow the instructions to run the free pre-sign checks before your agent signs.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/txguard.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| REST API | `https://txguard.aiutino-sfida.workers.dev/v1/*`; OpenAPI at https://txguard.aiutino-sfida.workers.dev/openapi.json |
| Free endpoints | `POST /v1/verdict`, `/v1/token-check`, `/v1/address-check`, `/v1/typed-data-check`, `/v1/x402-check`, `/v1/guard`, `/v1/batch-guard`; `GET /v1/credit-balance` |
| Paid x402 endpoints (USDC on Base) | `POST /v1/pump-check` 0.005 · `POST /v1/address-screen` 0.005 · `POST /v1/preflight`, `/v1/token-verdict`, `/v1/address-report`, `/v1/typed-data-report`, `/v1/guard-report`, `/v1/x402-report` 0.01 · `POST /v1/safe-swap` 0.015 (+ 0.15% SwapRail fee) · `POST /v1/batch-token-verdict`, `/v1/batch-guard-report` 0.03 · `POST /v1/wallet-audit` 0.05 · `POST /v1/credit-pass` 1.00 (prices in USDC, from [`/v1/pricing`](https://txguard.aiutino-sfida.workers.dev/v1/pricing)) |
| x402 discovery | https://txguard.aiutino-sfida.workers.dev/.well-known/x402 (x402 v2, `exact`, `eip155:8453`) |
| MCP | `POST https://txguard.aiutino-sfida.workers.dev/mcp` (Streamable HTTP, 21 tools) |
| A2A | `POST https://txguard.aiutino-sfida.workers.dev/a2a` (JSON-RPC 2.0, A2A x402 extension v0.1); Agent Card at https://txguard.aiutino-sfida.workers.dev/.well-known/agent-card.json |
| SDKs | https://txguard.aiutino-sfida.workers.dev/sdk/txguard.mjs (JS/TS), https://txguard.aiutino-sfida.workers.dev/sdk/txguard.py (Python) |
| Agent Skills | `npx skills add idioma/txguard` |

---

## Verification

Last verified **2026-12-26**.

Sources:
- https://txguard.aiutino-sfida.workers.dev/skill.md
- https://txguard.aiutino-sfida.workers.dev/.well-known/x402
- https://txguard.aiutino-sfida.workers.dev/llms.txt
- https://txguard.aiutino-sfida.workers.dev/openapi.json

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
