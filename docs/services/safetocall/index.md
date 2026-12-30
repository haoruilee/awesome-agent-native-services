---
title: "SafeToCall | Agent-Native Services"
service_name: "SafeToCall"
description: "SafeToCall checks a token or contract before an AI agent sends money to it"
permalink: /services/safetocall/
page_kind: service
service_slug: "safetocall"
category_slug: "commerce-and-payments"
category_label: "Commerce & Payments"
hero_image: "/assets/images/editorial-commerce.webp"
image: "/assets/images/editorial-commerce.webp"
classification: "agent-native"
dossier_path: "services/commerce-and-payments/safetocall.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/safetocall.md"
tagline: "SafeToCall checks a token or contract before an AI agent sends money to it"
verified_at: "2026-12-29"
website: "https://safetocall.xyz"
repository: "https://github.com/AvrahamAdvisory/safetocall-mcp"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Commerce &amp; Payments</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT for the client package and the skill. The hosted checking engine is closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · REST · SDK · A2A · openapi · json rpc · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://safetocall.xyz" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://safetocall.xyz/docs" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/AvrahamAdvisory/safetocall-mcp" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/safetocall.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

SafeToCall answers one question before an agent makes a swap, an approval or a deposit: what is known right now about the token or contract at this address? The agent sends a chain id and one address. The answer is `no_flags_found`, `caution` or `stop`, with a reason and `not_checked[]`, the list of what the answer did not look at.

For a contract or a spender, when readable, the answer covers change and control: whether the code was upgraded recently, whether a timelock change is queued and when it can execute, and who can change the contract (a single key, a multisig or a timelock). For a token it also covers owner powers such as mint, pause and blacklist. On Ethereum, Base and Arbitrum it adds a simulated small buy and sell, taxes and liquidity when the token has a main WETH pool; the sell test does not run on the other supported chains. Supported chains: Ethereum, Base, Arbitrum One, Optimism, Polygon, BNB Smart Chain and Robinhood Chain.

SafeToCall is read-only. It holds no money and no keys, and it sends no transactions. It is not a wallet, a payment rail or an audit.

**Limits to know before relying on it:**

- The answer is advice. SafeToCall cannot block a transaction by itself; the wallet, the agent host or client code that the operator installs has to act on it.
- It checks an address, not the full unsigned transaction. It does not see amounts, calldata or intent.
- `no_flags_found` means no warning sign in the checks that ran. It is not a guarantee and not an audit.
- A large, established token can get `no_flags_found` while its issuer can still mint, pause or block addresses. The free answer says that such powers exist and does not list them; https://safetocall.xyz/llms.txt says to treat it as a `caution` until the full answer has been read.
- Known misses are published at https://safetocall.xyz/accuracy. Two examples from that page: in the run of 2026-12-11, 5 of 17 known honeypot tokens got `caution` and not `stop`; in the replay of 2026-12-10, one known incident on Arbitrum One got `no_flags_found` 24 hours and 1 hour before the change. Later releases are not covered until the next run.
- A change made with no queue gives no specific warning in advance. On Base, Optimism and BNB Smart Chain the upgrade history comes from recent log windows, not from the full history.

---

## Agent-facing interfaces

- **Catalog protocols:** URL onboarding, Agent Skill, MCP, REST, SDK, A2A, openapi, json rpc, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

```
Read https://safetocall.xyz/llms.txt and follow the instructions to check a contract before you send to it.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/commerce-and-payments/safetocall.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| MCP | `POST https://safetocall.xyz/mcp` (Streamable HTTP, 1 tool, free and rate limited) |
| REST API | Paid routes on `https://safetocall.xyz`: `GET /v1/check?chain_id=..&address=..`, the same check at `/v1/contract/{chain_id}/{address}`, and `/v1/changed-since/{chain_id}/{address}`; OpenAPI at https://safetocall.xyz/openapi.json |
| x402 | Version 2, scheme `exact`, USDC on Base Mainnet (`eip155:8453`): $0.02 cached, $0.05 fresh; manifest at https://safetocall.xyz/.well-known/x402, prices at https://safetocall.xyz/pricing |
| Free HTTP routes | `GET /v1/sample` (example answers for fixed demo addresses), `POST /v1/verify`, `GET /v1/signer`, `GET /v1/health` |
| Free use of the paid routes | 5 calls a day per signing address (`GET /v1/free-tier` explains the signed header; 1,000 a day in total), or a free developer key from `POST /v1/keys/free` (100 checks a day; a cached answer uses 1, a fresh one 2.5) |
| Prepaid API keys | Check packs are listed at https://safetocall.xyz/pricing |
| A2A | JSON-RPC at `https://safetocall.xyz/a2a/v1` (free, shares the MCP limits); Agent Card at https://safetocall.xyz/.well-known/agent-card.json |
| Client packages | npm [`safetocall`](https://www.npmjs.com/package/safetocall) (viem, ethers, Vercel AI SDK) and PyPI [`safetocall`](https://pypi.org/project/safetocall/) (web3.py), both MIT |
| Agent Skills | `npx skills add safetocall/skills` |
| Beta routes, not covered by this entry | `GET /v1/solana/token/{mint}` and `POST /v1/admin-sign-check` (Safe multisig transactions). The publisher claims no accuracy figures for them |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://safetocall.xyz/llms.txt
- https://safetocall.xyz/openapi.json
- https://safetocall.xyz/.well-known/x402
- https://safetocall.xyz/.well-known/agent-card.json
- https://safetocall.xyz/accuracy
- https://safetocall.xyz/changelog

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Collection</small><strong>← Commerce &amp; Payments</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
