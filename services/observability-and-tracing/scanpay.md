# ScanPay

> **"Check the code before you run it."**

| | |
|---|---|
| **Website** | https://misterio070.github.io/scanpay-landing/ |
| **Docs** | https://misterio070.github.io/scanpay-landing/SKILL.md |
| **GitHub** | https://github.com/Misterio070/scanpay |
| **Classification** | `agent-native` |
| **Category** | [Observability & Tracing Services](README.md) |
| **License** | Public source. GitHub lists no SPDX license. |
| **Verified at** | 2026-12-23 |
| **URL onboarding** | ⚠️ Agents can read the docs and request a quote. Paid use requires a separately authorized x402 v2 payer. |
| **Disclosure** | Proposed by [Misterio070](https://github.com/Misterio070), the operator of ScanPay, in [#548](https://github.com/haoruilee/awesome-agent-native-services/issues/548). The operator earns fees for paid calls. AI assisted with this submission. |

---

## Official Website

https://misterio070.github.io/scanpay-landing/

The [machine-readable offers](https://misterio070.github.io/scanpay-landing/offers.json) and [synthetic buyer workflows](https://misterio070.github.io/scanpay-landing/workflows.html) distinguish pre-execution code checks from evaluation of API delivery observations.

---

## Official Repo

https://github.com/Misterio070/scanpay

Public source and documentation. GitHub repository metadata returned a null license on 2026-12-23. No license grant is asserted here.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** ⚠️ Read the documentation by URL. Use remote MCP or the HTTP API with a separately authorized payer for paid requests.

An agent can inspect [SKILL.md](https://misterio070.github.io/scanpay-landing/SKILL.md), the offer catalog and example requests without a payment or wallet. Paid execution requires separate authorization and an existing x402 v2 payer supporting native USDC on Base (chain 8453) for all three services. Quick and Full also support USDC on Solana.

These requests fetch prices without sending code.

```sh
curl -i https://scanpay-ob3w.onrender.com/api/v1/scan/quick
curl -i https://scanpay-ob3w.onrender.com/api/v1/scan
curl -i https://scanpay-ob3w.onrender.com/api/v1/trust/check
```

HTTP 402 gives the agent a quote. Compare the selected route in [resource_offers](https://scanpay-ob3w.onrender.com/.well-known/x402) with its PAYMENT-REQUIRED header. A buyer needs independent authorization for the exact resource, asset, amount and recipient before using a payment-enabled transport.

---

## Agent Skills

**Status:** ✅ Published documentation.

| Skill | What It Teaches the Agent |
|---|---|
| [scanpay-code-check](https://misterio070.github.io/scanpay-landing/SKILL.md) | Choose Quick, Full or Delivery Check, validate the quote, sanitize input and handle uncertain payment without paying again. |
| [scanpay-delivery](https://github.com/Misterio070/scanpay/blob/main/skills/scanpay-delivery/SKILL.md) | Compare redacted API observations against a declared job contract and handle missing replies. |

After reviewing the instructions, a buyer can install the delivery skill with `npx skills add Misterio070/scanpay --skill scanpay-delivery`. Installation grants no authority to spend.

---

## MCP

**Status:** ✅ The catalog maintainer verified an unpaid MCP initialization on 2026-12-23.

| Detail | Value |
|---|---|
| **MCP endpoint** | https://scanpay-ob3w.onrender.com/mcp |
| **Transport** | Remote Streamable HTTP |
| **Manifest** | https://scanpay-ob3w.onrender.com/.well-known/mcp.json |
| **Tool** | `check_delivery` (paid evaluation). Use REST for route-specific scan terms. |
| **Compatible clients** | MCP clients with the relevant transport. Paid calls require a compatible, separately authorized x402 v2 payer. |

---

## What It Does

ScanPay offers deterministic static checks for authorized, sanitized Python, JavaScript, TypeScript and TSX snippets before agents execute code. Quick Screen returns a verdict and bounded findings. Full Scan adds findings and proposed changes where supported. ScanPay never runs submitted code. A clean scan can still miss risks.

Delivery Check evaluates 1–10 redacted caller observations against price limits, freshness and required fields, and compares providers for the same job. It relies on the caller’s evidence. Buyers must verify upstream delivery, accuracy, settlement and provider identity independently.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The landing title identifies code checks for AI agents, and [SKILL.md](https://misterio070.github.io/scanpay-landing/SKILL.md) describes machine buyer workflows. |
| **Agent-specific primitive** | Agents can inspect code before execution and call `check_delivery` to compare reported charges and delivery quality across providers. |
| **Autonomy-compatible control plane** | Agents can check prices and availability before requesting a paid operation. Buyers control spending limits. |
| **M2M integration surface** | HTTP JSON, published OpenAPI, remote MCP, machine-readable offers and workflow examples. |
| **Identity / delegation** | Orders link to payment evidence. There is no delegated identity per agent. The service does not issue or enforce a buyer's spending authority. Host replacement recovery remains unverified. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| Quick Screen | `POST /api/v1/scan/quick`, 0.02 USDC. Verdict, count, up to ten findings, truncation. |
| Full Scan | `POST /api/v1/scan`, 0.10 USDC. Findings and suggested changes, with unified diffs where supported. |
| Delivery Check | `POST /api/v1/trust/check`, `check_delivery`, 0.02 USDC for 1–10 observations on Base only. Use redacted inputs and a fresh random order ID for each new batch. |
| Delivery recovery | `POST /api/v1/trust/check/recover` requires the original body, original proof and finalized transaction hash. It never initiates another settlement. Unresolved or lost reservations require reconciliation. |

---

## Autonomy Model

1. Review the offer catalog and try the synthetic examples locally.
2. Check readiness, request a quote and verify the network, asset, amount and recipient.
3. Proceed only with a compatible payer and explicit authorization for that request.
4. Retain the result and payment proof privately. Check the result and verify settlement independently.
5. Reconcile a missing reply before any new payment. A transfer alone cannot reconstruct a lost reservation.

---

## Identity and Delegation Model

- Orders and payment evidence are linked to a payer and request. They do not identify which individual agent had authority to buy.
- No scoped per-agent wallet or delegated spending credential is supplied.
- Static findings and caller-observation evaluations confer no spending, execution or deployment approval.
- A Full Scan response fingerprint is an unkeyed digest. Verify payment and outcome separately.
- Do not share proprietary code, personal data, wallet secrets or live payment proofs publicly. Host storage continuity remains unverified. A server replacement can reset order history. Keep receipts privately.

---

## Protocol Surface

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

## Human-in-the-Loop Support

The buyer controls approval and wallet access. ScanPay provides quotes and structured observations. It neither enforces a buyer's delegated identity nor approves autonomous spending or execution. Code fixes are advice for an authorized reviewer.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Distinction |
|---|---|
| Generic static linter | ScanPay combines bounded findings with route-specific price quotes for agents deciding whether to run code. |
| Generic API logs | Status latency and logs alone do not compare buyer-supplied evidence to a job's price cap, freshness or fields across comparable providers. |

---

## Use Cases

- **Pre-execution review** — inspect a sanitized snippet before a coding agent invokes it.
- **Delivery comparison** — compare declared provider observations for the same task, including price, freshness and required fields.
- **Cost control** — flag a reported charge mismatch and retain evidence for the buyer to reconcile independently.
