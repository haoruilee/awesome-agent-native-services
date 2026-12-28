# TxGuard

> **"Know what a transaction or token will do before your agent signs."**

| | |
|---|---|
| **Website** | https://txguard.aiutino-sfida.workers.dev |
| **Docs** | https://txguard.aiutino-sfida.workers.dev/skill.md, https://txguard.aiutino-sfida.workers.dev/llms.txt, https://txguard.aiutino-sfida.workers.dev/docs, OpenAPI at https://txguard.aiutino-sfida.workers.dev/openapi.json, pricing at https://txguard.aiutino-sfida.workers.dev/v1/pricing |
| **GitHub** | https://github.com/idioma/txguard (MIT) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **URL onboarding** | ⭐ Read https://txguard.aiutino-sfida.workers.dev/skill.md and follow the instructions for the 8 free, zero-signup core checks. Paid deep forensic/batch routes require an already authorized Base Mainnet x402 wallet and budget. |
| **Publisher** | Published from the `idioma` GitHub account, which also maintains the TxGuard repository and opened the proposal in [issue #601](https://github.com/haoruilee/awesome-agent-native-services/issues/601). Publisher submission; any revenue from paid routes goes to the service's receiving wallet |
| **Verified at** | 2026-12-26 |
| **Latest-month signal** | Checked 2026-12-27: the homepage, [`/skill.md`](https://txguard.aiutino-sfida.workers.dev/skill.md), [`/.well-known/x402`](https://txguard.aiutino-sfida.workers.dev/.well-known/x402), [`/llms.txt`](https://txguard.aiutino-sfida.workers.dev/llms.txt) and [OpenAPI](https://txguard.aiutino-sfida.workers.dev/openapi.json) returned HTTP 200. `/health` reported `2.44.0`; unauthenticated MCP `initialize` on `POST /mcp` returned `serverInfo` `txguard` `2.44.0`, and `tools/list` returned 21 tools. A free `POST /v1/verdict` call returned a `BLOCK` verdict with an EIP-191 `attestation`; unpaid `POST /v1/preflight` returned HTTP 402 |

---

## Official Website

https://txguard.aiutino-sfida.workers.dev

Agent pages: https://txguard.aiutino-sfida.workers.dev/skill.md, https://txguard.aiutino-sfida.workers.dev/llms.txt, https://txguard.aiutino-sfida.workers.dev/llms-install.md, https://txguard.aiutino-sfida.workers.dev/x402 (x402 guide), https://txguard.aiutino-sfida.workers.dev/verify (verify signed attestations), https://txguard.aiutino-sfida.workers.dev/benchmark (public benchmark)

---

## Official Repo

https://github.com/idioma/txguard — MIT-licensed source of the Cloudflare Worker, the stdio MCP entry (`stdio.mjs`), JS/TS and Python SDKs, framework adapters and three Agent Skills.

---

## ⭐ How to Use (Agent Onboarding)

**⭐ URL Onboarding:**

```
Read https://txguard.aiutino-sfida.workers.dev/skill.md and follow the instructions to run the free pre-sign checks before your agent signs.
```

The 8 free core checks (MCP tools `tx_verdict`, `token_check`, `wallet_guard`, `batch_wallet_guard`, `typed_data_check`, `address_check`, `x402_check`, `credit_balance`) need no account, API key or sign-up. Paid deep forensic and batch routes are priced in USDC on Base Mainnet over x402 and require an already authorized Base Mainnet x402 wallet and budget; an agent without spending rules from its operator should ask before paying.

**MCP:**

```
claude mcp add --transport http txguard https://txguard.aiutino-sfida.workers.dev/mcp
```

**Coding-time Skill:**

```
npx skills add idioma/txguard
```

**SDK / REST:**

```bash
curl -s -X POST https://txguard.aiutino-sfida.workers.dev/v1/verdict \
  -H 'content-type: application/json' \
  -d '{"chain":"base","from":"0xYOUR_WALLET","to":"0x...","data":"0x...","value":"0"}'
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add idioma/txguard
```

| Skill | What It Teaches the Agent |
|---|---|
| `txguard-preflight` | Simulate unsigned EVM and Solana transactions on live state before signing to catch drainers, malicious approvals and honeypots |
| `txguard-token-safety` | Screen ERC-20 and Solana tokens for honeypots, hidden buy/sell taxes, mint/freeze authority and Token-2022 hazards before buying or swapping |
| `txguard-eip712-firewall` | Inspect EIP-712 typed-data signatures (Permit, Permit2, Seaport, SafeTx, EIP-7702) and x402 payment authorizations before signing |

Source: [`skills/`](https://github.com/idioma/txguard/tree/main/skills) and [`skills.sh.json`](https://github.com/idioma/txguard/blob/main/skills.sh.json) in the repository. The hosted [`/skill.md`](https://txguard.aiutino-sfida.workers.dev/skill.md) is the URL-onboarding document.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `POST https://txguard.aiutino-sfida.workers.dev/mcp` (remote, no API key); stdio via `stdio.mjs` in the repository |
| **Transport** | Streamable HTTP. Unauthenticated `initialize` on 2026-12-27 returned `serverInfo.name` `txguard`, version `2.44.0` |
| **Tools** | 21 (`tools/list`, 2026-12-27): 8 free (`tx_verdict`, `token_check`, `wallet_guard`, `batch_wallet_guard`, `typed_data_check`, `address_check`, `x402_check`, `credit_balance`) and 13 paid x402 tools (`tx_preflight`, `token_verdict`, `batch_token_verdict`, `address_report`, `typed_data_report`, `guard_report`, `batch_guard_report`, `x402_report`, `pump_check`, `address_screen`, `safe_swap`, `wallet_audit`, `credit_pass`) |
| **Paid tools** | An unpaid call returns the x402 v2 `PaymentRequired`; the client retries with `params._meta["x402/payment"]` (or `arguments.x402_payment`), or uses a Credit Pass key |
| **Registry** | Official MCP Registry `dev.workers.aiutino-sfida.txguard/txguard`; MCP Server Card at https://txguard.aiutino-sfida.workers.dev/.well-known/mcp/server-card.json |
| **Compatible Clients** | Any client that supports remote Streamable HTTP MCP servers (Claude Code, Cursor, Codex CLI, OpenClaw); stdio-only clients via `npx -y mcp-remote https://txguard.aiutino-sfida.workers.dev/mcp` |

---

## What It Does

TxGuard is a pre-sign check for AI agents that hold wallets. Before an agent signs or broadcasts a transaction, token approval, swap or EIP-712 signature, it sends the unsigned payload to TxGuard. TxGuard simulates it on live chain state and returns `ALLOW`, `WARN` or `BLOCK` with a `riskScore` (0-100), machine-readable `reasonCodes` and an EIP-191 attestation that anyone can check at https://txguard.aiutino-sfida.workers.dev/verify. Checks cover transaction simulation, token honeypot and tax screening (buy and sell-back simulation), address/contract inspection, EIP-712 typed data, x402 payment authorizations, and wallet or bundle policy guards.

Supported chains listed by the service: Base, Ethereum, Arbitrum, Optimism, Polygon, BSC, Avalanche, Gnosis, Linea, Unichain, Scroll, zkSync and Solana (12 EVM chains + Solana).

The verdict checks are free. Optional paid forensic reports add asset changes, approval details, sell-back tests, decoded calls and remediation calldata. They are paid per call in USDC on Base (`eip155:8453`) over x402 (v1 `X-PAYMENT` or v2 `PAYMENT-SIGNATURE`), priced from 0.005 to 0.05 USDC; a prepaid Credit Pass (`POST /v1/credit-pass`, 1.00 USDC for 150 credits, 90-day validity) can be used instead via `X-TxGuard-Key`. The service states that payment is settled only after the report is produced and that failed checks are not charged.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Know what a transaction or token will do before your agent signs." — [homepage](https://txguard.aiutino-sfida.workers.dev); `/skill.md` describes a "Pre-sign firewall for AI agent wallets" |
| **Agent-specific primitive** | Pre-sign simulation of the exact unsigned transaction, token or typed-data payload an autonomous agent is about to sign, returning a signed `ALLOW` / `WARN` / `BLOCK` verdict with reason codes, plus an `upgrade` object in every free response pointing to the matching paid report |
| **Autonomy-compatible control plane** | Free checks need no account, key or human step. Paid reports use stateless x402 wallet payments or a prepaid credit key; the agent decides from the verdict without per-call human confirmation, within whatever spending rules its operator set |
| **M2M integration surface** | REST (`/v1/*`) with OpenAPI, remote Streamable HTTP MCP (`/mcp`), Google A2A JSON-RPC 2.0 (`/a2a`), `/skill.md`, `/llms.txt`, `/.well-known/x402`, `/apis.json`, JS/TS and Python SDKs, Agent Skills |
| **Identity / delegation** | No per-agent identity. Free calls are anonymous; paid calls are attributed to the paying x402 wallet (or the Credit Pass key). Verdicts are advisory and signed by TxGuard's signer; TxGuard holds no user keys and does not enforce the verdict |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Signed verdict** | `ALLOW` / `WARN` / `BLOCK` with `riskScore`, `reasonCodes` and an EIP-191 `attestation` (signer `0xf28447Bc4609Bf319B5aFA9468C5Bd9EcC1f8A25`) |
| **Transaction simulation** | Free `POST /v1/verdict`; paid forensic `POST /v1/preflight` (0.01 USDC) |
| **Token honeypot / tax screen** | Free `POST /v1/token-check`; paid `POST /v1/token-verdict` (0.01), `POST /v1/pump-check` (0.005), batch `POST /v1/batch-token-verdict` (0.03) |
| **EIP-712 signature check** | Free `POST /v1/typed-data-check`; paid `POST /v1/typed-data-report` (0.01) |
| **Address / counterparty check** | Free `POST /v1/address-check`; paid `POST /v1/address-report` (0.01), `POST /v1/address-screen` (0.005) |
| **Wallet policy guard** | Free `POST /v1/guard` and `POST /v1/batch-guard`; paid `POST /v1/guard-report` (0.01) and `POST /v1/batch-guard-report` (0.03) with remediation calldata |
| **x402 payment authorization check** | Free `POST /v1/x402-check`; paid `POST /v1/x402-report` (0.01) |
| **Upgrade pointer** | `upgrade` object (`endpoint`, `mcpTool`, `priceUsdc`) in free responses |
| **Credit Pass** | `POST /v1/credit-pass` (1.00 USDC = 150 credits, 90 days); balance via free `GET /v1/credit-balance` |

---

## Autonomy Model

1. The agent reads https://txguard.aiutino-sfida.workers.dev/skill.md (or connects the MCP server / A2A endpoint).
2. Before signing, it calls a free check, e.g. `POST /v1/verdict` or MCP `tx_verdict`, with the unsigned payload.
3. It receives `ALLOW`, `WARN` or `BLOCK` with reason codes and a signed attestation.
4. If it needs forensic detail, it can replay the same body to the paid endpoint named in `upgrade.endpoint`, paying in Base USDC over x402 or with a Credit Pass key, if it has an authorized wallet and budget.
5. The calling wallet or host applies the result: the service's guidance is never to sign on `BLOCK` and to review `WARN` before signing.

---

## Identity and Delegation Model

- Free checks are anonymous: no account, API key or agent identity.
- Paid routes are attributed to the paying x402 wallet on Base (or to a prepaid Credit Pass key sent as `X-TxGuard-Key`), not to a separate per-agent identity.
- TxGuard never holds or uses the caller's signing keys; it only simulates unsigned payloads.
- Verdicts are advisory. The calling wallet, agent host or policy layer must enforce `BLOCK` / `WARN`; TxGuard cannot stop a signature by itself.
- Attestations are EIP-191 signatures from TxGuard's published signer and can be verified at https://txguard.aiutino-sfida.workers.dev/verify.
- Disclosure: this entry was submitted from the `idioma` account that publishes TxGuard (see [issue #601](https://github.com/haoruilee/awesome-agent-native-services/issues/601)).

---

## Protocol Surface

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

## Human-in-the-Loop Support

No human step is needed for the free checks. A `WARN` verdict is meant to be reviewed before signing, and that review can be done by the agent's own policy or by a person. Paid routes spend Base USDC, so an agent without spending rules from its operator should ask before paying. A person can verify any attestation at https://txguard.aiutino-sfida.workers.dev/verify.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Block explorer / token pages** | Human-facing pages for reading history; no machine verdict on the exact unsigned payload an agent is about to sign |
| **Generic JSON-RPC simulation (`eth_call`, `eth_simulateV1`)** | Returns raw traces that the caller must interpret; no `ALLOW` / `WARN` / `BLOCK` verdict, reason codes or signed attestation designed for an agent to act on |
| **Wallet UI transaction previews** | Shown to a person in a wallet interface, not exposed as an agent-callable pre-sign check |

---

## Use Cases

- **Pre-sign transaction check** — simulate an unsigned swap, transfer or approval and act on the signed verdict before signing.
- **Token screening** — check a token for honeypot or tax behavior before an agent buys it.
- **Typed-data firewall** — screen Permit, Permit2, Seaport or x402 payment authorizations before signing EIP-712 data.
- **Bundle policy guard** — check a sequence of unsigned transactions against wallet policy before execution.
- **Verifiable record** — keep the EIP-191 attestation so the agent's operator can verify later what was checked.
