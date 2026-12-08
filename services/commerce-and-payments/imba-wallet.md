# IMBA Wallet (Agent API & MCP)

> **"IMBA Agent API: prepaid USDT catalog for autonomous agents"**

| | |
|---|---|
| **Website** | https://imbawallet.com/ |
| **Docs** | https://api-docs.imbawallet.com/agent |
| **GitHub** | https://github.com/IMBAwallet/agent-mcp |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | MIT (`IMBAwallet/agent-mcp`, `@imba_wallet/agent-mcp-docs`, `@imba_wallet/agent-mcp`); hosted wallet/issuing backend is proprietary (Asha Wallet LLC) |
| **Latest-month signal** | Checked 2026-12-08: [agent llms.txt](https://imbawallet.com/llms-agent.txt), [OpenAPI 3.0.3](https://imbawallet.com/openapi/agent.json), [discovery manifest](https://imbawallet.com/.well-known/imba-agent.json), and [agent docs](https://api-docs.imbawallet.com/agent) returned HTTP 200. Hosted Streamable HTTP `initialize` returned HTTP 200 on both `https://imbawallet.com/mcp/docs` (`com.imbawallet/agent-docs` 0.1.5, keyless read-only tools) and `https://imbawallet.com/mcp/spend` (`com.imbawallet/agent` 0.1.5). npm packages `@imba_wallet/agent-mcp-docs` 0.1.5 and `@imba_wallet/agent-mcp` 0.1.4 and MIT repo `IMBAwallet/agent-mcp` are live. |
| **Verified at** | 2026-12-08 |

---

## Official Website

https://imbawallet.com/

Agent onboarding documentation and machine-readable entry points live at https://api-docs.imbawallet.com/agent, https://imbawallet.com/llms-agent.txt, https://imbawallet.com/.well-known/imba-agent.json, and https://imbawallet.com/openapi/agent.json.

---

## Official Repo

https://github.com/IMBAwallet/agent-mcp

MIT-licensed repository packaging the stdio/Docker MCP servers (`@imba_wallet/agent-mcp-docs`, `@imba_wallet/agent-mcp`), Claude Code plugin marketplace manifest (`.claude-plugin/marketplace.json`), and Agent Skill (`skills/imba-agent/SKILL.md`).

---

## How to Use (Agent Onboarding)

> **⭐ URL Onboarding: an agent reads one machine-readable file, generates an Ed25519 keypair, and registers its own prepaid wallet without human UI setup.**

**One-sentence instruction:**

```
Read https://imbawallet.com/llms-agent.txt and follow the instructions
```

**Interaction pattern:** `URL Onboarding` ⭐ — permissionless Ed25519 agent self-registration.

```bash
# Hosted keyless read-only Docs MCP (Streamable HTTP, no API key required):
claude mcp add --transport http imba-docs https://imbawallet.com/mcp/docs

# Hosted Ed25519 Spend MCP (Streamable HTTP, prepaid balance required for purchases):
claude mcp add --transport http imba-spend https://imbawallet.com/mcp/spend

# Local stdio Docs MCP (npm):
npx -y @imba_wallet/agent-mcp-docs@0.1.5

# Agent Skill install:
npx skills add IMBAwallet/agent-mcp --skill imba-agent
```

An operator funds the agent's isolated prepaid USDT balance; the agent signs each spend request with its own Ed25519 private key.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add IMBAwallet/agent-mcp --skill imba-agent
```

Claude Code plugin marketplace install:

```text
/plugin marketplace add IMBAwallet/agent-mcp
```

| Skill | What It Teaches the Agent |
|---|---|
| `imba-agent` | Permissionless Ed25519 registration, reading catalog pricing via keyless docs MCP, and executing bounded prepaid purchases (virtual Visa/Mastercard cards, travel eSIMs, and digital gift cards) |

---

## MCP

**Status:** ✅ Available — keyless docs server + Ed25519-authenticated spend server

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/IMBAwallet/agent-mcp |
| **Registry IDs** | `com.imbawallet/agent-docs` (`0.1.5`) and `com.imbawallet/agent` (`0.1.5`) in the Official MCP Registry |
| **Hosted Endpoints** | `https://imbawallet.com/mcp/docs` (keyless read-only docs & catalog pricing) and `https://imbawallet.com/mcp/spend` (Ed25519-signed prepaid spend) |
| **Transport** | Streamable HTTP (hosted) and stdio (`npx -y @imba_wallet/agent-mcp-docs@0.1.5`, `@imba_wallet/agent-mcp`, Docker) |
| **Auth** | None for `/mcp/docs`; per-request Ed25519 cryptographic signature for `/mcp/spend` |
| **Compatible Clients** | Claude Code, Claude Desktop, Cursor, Codex CLI, Gemini CLI, and any MCP Streamable HTTP / stdio client |

---

## What It Does

IMBA Wallet Agent API & MCP provides isolated, prepaid USDT spending wallets designed for autonomous AI agents to purchase real-world digital goods and payment instruments without exposing a human's bank account or an unconstrained crypto hot wallet.

The surface is split into two distinct MCP servers and an OpenAPI 3.0.3 REST contract: a keyless read-only documentation and catalog server (`https://imbawallet.com/mcp/docs`) for zero-credential discovery, and an Ed25519-signed prepaid spend server (`https://imbawallet.com/mcp/spend`) for issuing virtual Visa/Mastercard cards, purchasing travel eSIM data plans across 150+ countries, and buying digital gift cards from a catalog of ~20,000 brands. Crucially, the agent API exposes **zero crypto-withdrawal or on-chain transfer endpoints**, strictly bounding blast radius to the prepaid catalog budget allocated by the operator.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | HowTo title: *"IMBA Agent API: prepaid USDT catalog for autonomous agents"* — [api-docs.imbawallet.com/agent](https://api-docs.imbawallet.com/agent) and [llms-agent.txt](https://imbawallet.com/llms-agent.txt) |
| **Agent-specific primitive** | Permissionless Ed25519 agent wallet self-registration, prepaid spend-only catalog boundary with zero crypto-withdrawal endpoints, and split keyless docs MCP vs. signed spend MCP |
| **Autonomy-compatible control plane** | Agents register keys, query catalog pricing, and complete card/eSIM/gift-card purchases autonomously without per-action human clicks, bounded strictly by the operator-funded prepaid balance |
| **M2M integration surface** | OpenAPI 3.0.3 (`https://imbawallet.com/openapi/agent.json`), machine discovery (`https://imbawallet.com/.well-known/imba-agent.json`, `llms-agent.txt`), Streamable HTTP MCP (`/mcp/docs`, `/mcp/spend`), stdio npm/Docker packages, and `SKILL.md` |
| **Identity / delegation** | Each agent generates and holds its own Ed25519 keypair; every spend request is signed per call with replay protection and attributed to that agent's isolated prepaid balance |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Permissionless Ed25519 Agent Wallet** | Agent-generated Ed25519 public key registers a dedicated prepaid spend wallet without human dashboard OAuth |
| **Spend-Only Prepaid Boundary** | Operator funds a capped USDT balance; API has zero crypto-withdrawal or external on-chain transfer endpoints |
| **Split Keyless Docs / Signed Spend MCP** | Separate `com.imbawallet/agent-docs` (no credentials) and `com.imbawallet/agent` (Ed25519 spend) servers prevent unnecessary key exposure during discovery |
| **Programmatic Virtual Cards** | Issue and manage virtual Visa/Mastercard cards for SaaS, cloud, and online checkout from prepaid agent funds |
| **Catalog Digital Goods (eSIM & Gift Cards)** | Machine-discoverable pricing and instant fulfillment for 150+ country travel eSIMs and ~20,000 digital gift cards |

---

## Autonomy Model

1. Agent reads `https://imbawallet.com/llms-agent.txt` or connects to keyless `https://imbawallet.com/mcp/docs` to inspect OpenAPI schemas and live catalog pricing.
2. Agent generates an Ed25519 keypair and self-registers its agent wallet via the documented registration endpoint.
3. Operator funds the agent's isolated prepaid USDT deposit address up to the desired budget cap.
4. Agent signs individual spend requests (virtual Visa/Mastercard issuance, travel eSIM purchase, or digital gift card fulfillment) with its Ed25519 key via REST or `https://imbawallet.com/mcp/spend`.
5. Spend stops automatically at zero prepaid balance; no endpoint exists for the agent to withdraw cryptocurrency to arbitrary external addresses.

---

## Identity and Delegation Model

- **Agent-generated Ed25519 identity:** Each agent holds its own Ed25519 keypair and signs every mutating request individually with timestamp/nonce replay guards.
- **Prepaid balance delegation:** Operators delegate purchasing authority by funding a bounded USDT amount rather than sharing a corporate credit card or hot-wallet seed phrase.
- **Zero withdrawal privilege:** Even if an agent key or prompt context is compromised, the API exposes no crypto-withdrawal or off-catalog transfer methods.
- **Separation of read vs. spend:** Discovery and pricing queries run against keyless `https://imbawallet.com/mcp/docs` so read-only agents never hold signing keys.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| URL Onboarding | `https://imbawallet.com/llms-agent.txt` (⭐ permissionless Ed25519 registration) and `https://imbawallet.com/.well-known/imba-agent.json` |
| Hosted MCP (Docs) | `https://imbawallet.com/mcp/docs` — Streamable HTTP, keyless (`com.imbawallet/agent-docs` 0.1.5) |
| Hosted MCP (Spend) | `https://imbawallet.com/mcp/spend` — Streamable HTTP, Ed25519 signed (`com.imbawallet/agent` 0.1.5) |
| Local MCP / Packages | `npx -y @imba_wallet/agent-mcp-docs@0.1.5`, `@imba_wallet/agent-mcp` (`0.1.4`), Docker images in `IMBAwallet/agent-mcp` |
| REST / OpenAPI | OpenAPI 3.0.3 at `https://imbawallet.com/openapi/agent.json`; docs at `https://api-docs.imbawallet.com/agent` |
| Agent Skills | `npx skills add IMBAwallet/agent-mcp --skill imba-agent` and `/plugin marketplace add IMBAwallet/agent-mcp` |

---

## Human-in-the-Loop Support

Operators control total exposure by choosing how much prepaid USDT to deposit into an agent's isolated wallet. Individual purchases within the funded balance execute autonomously without per-action clicks, while spend stops hard when the prepaid balance is exhausted.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Standard crypto hot wallet** | Exposes arbitrary on-chain transfers and full wallet drain risk under prompt injection; cannot natively issue virtual Visa/Mastercard cards or fulfill eSIM/gift-card catalogs |
| **Human corporate credit card / consumer fintech app** | Requires human KYC/app login and exposes high credit limits without permissionless Ed25519 agent registration or split keyless/signed MCP tooling |
| **Generic payment processor (Stripe / PayPal)** | Built for merchant checkout and human accounts, not autonomous agent-initiated spend on prepaid cards, travel eSIMs, and digital gift cards |

---

## Use Cases

- **Autonomous SaaS & API purchasing** — coding or operations agents issue prepaid virtual Visa/Mastercard cards to pay for cloud, API, or SaaS tools within a hard budget cap.
- **Travel & field agent provisioning** — travel assistant agents purchase instant data eSIMs across 150+ countries on behalf of travelers.
- **Automated rewards & fulfillment** — incentive or support agents programmatically buy digital gift cards (~20,000 brands) from a bounded prepaid catalog balance.
- **Zero-key catalog exploration** — research agents query live card/eSIM/gift-card pricing via keyless `https://imbawallet.com/mcp/docs` without handling signing credentials.
