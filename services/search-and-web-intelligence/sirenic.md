# Sirenic

> **"Check a European company in one call, against the official registers."**

| | |
|---|---|
| **Website** | https://api.sirenic.eu/en |
| **Docs** | https://api.sirenic.eu/llms.txt |
| **GitHub** | https://github.com/sirenic-eu/sirenic-mcp |
| **License** | MIT (local MCP server [sirenic-eu/sirenic-mcp](https://github.com/sirenic-eu/sirenic-mcp)); the hosted API is not open source |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **Verified at** | 2026-12-17 |
| **URL onboarding** | ⭐ `Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.` |
| **Disclosure** | Proposed by [kopko13](https://github.com/kopko13), who disclosed that they operate Sirenic, in [#405](https://github.com/haoruilee/awesome-agent-native-services/issues/405). |
| **Latest-month signal** | Checked 2026-12-17: [homepage](https://api.sirenic.eu/en), [auth.md](https://api.sirenic.eu/auth.md), [llms.txt](https://api.sirenic.eu/llms.txt), [OpenAPI](https://api.sirenic.eu/openapi.json) 3.1.0, [x402 manifest](https://api.sirenic.eu/.well-known/x402.json), [Agent Card](https://api.sirenic.eu/.well-known/agent-card.json) and [Agent Skills index](https://api.sirenic.eu/.well-known/agent-skills/index.json) HTTP 200. Free `GET /v1/suggestions?q=airbus` and `GET /v1/reperer?texte=airbus` HTTP 200. Unauthenticated `GET /v1/entreprise/552032534` HTTP 402, x402 v2 scheme `exact`, $0.01 in USDC or EURC on Base (`eip155:8453`), with a `PAYMENT-REQUIRED` header. Remote MCP `POST https://api.sirenic.eu/mcp` `initialize` HTTP 200 as `sirenic` 1.2.1; `tools/list` returned 119 tools with no credential. OAuth connector `POST /mcp/connecteur` HTTP 401 without a token. [sirenic-eu/sirenic-mcp](https://github.com/sirenic-eu/sirenic-mcp) is MIT; npm `sirenic-mcp` 0.2.0. |

---

## Official Website

https://api.sirenic.eu/en

The English homepage carries the tagline above and adds: "Registry, officers, filed accounts, default score, sanctions. For developers, compliance teams and AI agents. Paid per call, no subscription. Every response is signed and sourced." The agent entry documents are [auth.md](https://api.sirenic.eu/auth.md) and [llms.txt](https://api.sirenic.eu/llms.txt).

---

## Official Repo

https://github.com/sirenic-eu/sirenic-mcp

MIT license. This is the local stdio MCP server (`npx -y sirenic-mcp`, Node.js 22 or later). Its tool definitions live in the repository, and each tool calls the Sirenic REST API and pays for the call by API key or x402. The hosted API, remote MCP server and A2A agent are not open source.

---

## ⭐ How to Use (Agent Onboarding)

> **⭐ URL Onboarding — read one document, then pay per call over x402. No account, no API key, no registration.**

**Interaction pattern:** `URL Onboarding` ⭐

**One-sentence instruction:**

```
Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.
```

[auth.md](https://api.sirenic.eu/auth.md) describes three ways in: "none needs a human in the loop except creating an API key." The first is x402: "Call any `GET /v1/...` route. Without payment you receive HTTP 402 with x402 payment requirements in the `PAYMENT-REQUIRED` header. Sign them with an x402 client and retry with `PAYMENT-SIGNATURE`. No account, no key, no registration."

Resolve a name for free first, with no credential:

```bash
curl "https://api.sirenic.eu/v1/suggestions?q=airbus"
```

Then call a paid route. Checked 2026-12-17 with no credential, `GET https://api.sirenic.eu/v1/entreprise/552032534` returned HTTP 402, x402 v2, scheme `exact`, amount `10000` ($0.01) in USDC or EURC on Base (`eip155:8453`).

The API key path (email and magic link at https://api.sirenic.eu/compte, 150 free calls a month) and the OAuth connector for chat assistants are optional. The x402 path does not use them. OpenAPI notes one exception to "no account": downloading some registry filings (`GET /v1/documents/{type}/{id}`, `type=actes`) answers 401 `compte_requis` and needs an API key.

---

## Agent Skills

**Status:** ✅ Available

Published in the Agent Skills discovery index at https://api.sirenic.eu/.well-known/agent-skills/index.json:

| Skill | What It Teaches the Agent |
|---|---|
| [`sirenic-company-data`](https://api.sirenic.eu/.well-known/agent-skills/sirenic-company-data/SKILL.md) | Look up and verify French and European companies from official registers: SIREN lookup, prospect lists, profiles, KYB files, default risk, sanctions screening, annual accounts, BODACC events, VAT and IBAN checks. Paid per request over x402 or with an API key |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Remote MCP** | https://api.sirenic.eu/mcp (Streamable HTTP; anonymous, paid tools take an `x_payment` or `api_key` argument) |
| **Shorter lists** | `POST https://api.sirenic.eu/mcp/fr` (58 tools) and `POST https://api.sirenic.eu/mcp/eu` (66 tools) |
| **OAuth connector** | https://api.sirenic.eu/mcp/connecteur (OAuth 2.1, billed to the consenting account) |
| **Local MCP** | `npx -y sirenic-mcp` (stdio), repo https://github.com/sirenic-eu/sirenic-mcp, env `SIRENIC_API_KEY` or `SIRENIC_WALLET_KEY` |
| **Tools** | 119 on 2026-12-17, for example `suggest_company_names`, `get_french_company_profile`, `get_french_company_kyb_file`, `screen_sanctions_lists` |
| **Compatible clients** | Claude Desktop, Claude Code, Cursor, and any Streamable HTTP or stdio MCP client |

Checked 2026-12-17 with no credential: `initialize` on `https://api.sirenic.eu/mcp` returned HTTP 200, server `sirenic` 1.2.1, protocol `2025-06-18`, and `tools/list` returned 119 tools.

---

## What It Does

Sirenic serves official company data for France and Europe: registry identity, officers, filed annual accounts, legal notices (BODACC), court decisions, default-risk scores, KYB files, sanctions screening, VAT and IBAN checks, and prospect lists. France is covered in depth from INSEE Sirene, INPI RNE and BODACC; European search and profiles come from national registers, with large groups worldwide through LEI/GLEIF.

Every call is paid on its own, over x402 in USDC or EURC on Base, or with an API key and prepaid credits at the same prices. A non-2xx response is never charged. Paid JSON responses are signed (Ed25519, `X-Sirenic-Signature`) and carry per-block `provenance` (register, licence, as-of date) and a `citation` line that the agent is asked to quote verbatim.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | x402 manifest: "French and European official company data for AI agents: company lookup, KYB verification, sanctions screening, annual accounts. Paid per call in USDC or EURC [...] over x402, no account, no API key." https://api.sirenic.eu/.well-known/x402.json — auth.md: "How an AI agent gets access to https://api.sirenic.eu." https://api.sirenic.eu/auth.md |
| **Agent-specific primitive** | A per-call HTTP 402 quote (x402 v2) that the agent signs with its own wallet and replays with `PAYMENT-SIGNATURE`. A `citation` line starts every paid JSON response. Two free routes turn a name or raw text into an identifier before paying (`GET /v1/suggestions`, `GET /v1/reperer`). The same catalogue is served as 119 MCP tools and 129 A2A skills with the a2a-x402 extension. |
| **Autonomy-compatible control plane** | The agent reads auth.md or llms.txt, calls a route, gets the 402 quote, signs it and retries, with no human step. Limits: the x402 client's default $1.00 per-payment cap (llms.txt names the routes that can exceed it), and in the local MCP server `SIRENIC_MAX_PER_CALL` (default $0.05) and `SIRENIC_MAX_PER_SESSION` (default $0.50); a quote above a cap is refused before anything is signed. |
| **M2M integration surface** | REST with OpenAPI 3.1, remote MCP, local MCP, A2A JSON-RPC at https://api.sirenic.eu/a2a, signed watchlist webhooks, llms.txt, llms-full.txt, auth.md and the Agent Skills index. No dashboard is needed on the x402 path. |
| **Identity / delegation** | On x402 the paying wallet identifies the payer for that call, and each settled call is an on-chain USDC or EURC transfer. On the key rail, calls are attributed to the key's account; the OAuth connector registers each client. auth.md: "No agent-provider identity assertions (ID-JAG), no anonymous claim ceremony, no client-credentials grant." The service is read-only apart from the agent's own payment and watchlists. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **x402 quote and retry** | HTTP 402 with `PAYMENT-REQUIRED`; the agent signs and retries with `PAYMENT-SIGNATURE`. No account or key. |
| **Free identifier helpers** | `GET /v1/suggestions?q=` (name to SIREN) and `GET /v1/reperer?texte=` (identifiers in raw text). Free, no key. |
| **Company profile and KYB** | `GET /v1/entreprise/{siren}` ($0.01), `GET /v1/kyb/{siren}` ($0.90), `GET /v1/score/defaillance/{siren}` ($0.10). |
| **Signed citation** | Paid JSON responses start with `citation`, derived from `provenance`, and carry an Ed25519 signature. |
| **Watchlists** | `GET /v1/surveillance/creer` and related routes, with signed webhooks when a company changes. |

---

## Autonomy Model

1. The agent reads https://api.sirenic.eu/auth.md and picks the x402 path.
2. If it only has a name or raw text, it calls `GET /v1/suggestions` or `GET /v1/reperer` for free.
3. It calls the paid route, for example `GET /v1/entreprise/{siren}`.
4. Without payment the response is HTTP 402 with x402 v2 `exact` requirements in `PAYMENT-REQUIRED` (USDC or EURC on Base).
5. It signs the quote from its own wallet, within its spending caps, and retries with `PAYMENT-SIGNATURE`.
6. The paid response comes back signed, with provenance and a citation to quote. An error response is not charged.
7. The API key and OAuth connector are optional alternatives and are not needed for this loop.

---

## Identity and Delegation Model

- On the x402 rail, the payer wallet identifies the agent for that call, separately from any user account.
- On the key rail, calls are attributed to the account that created the key (`srn_live_…`).
- The OAuth connector issues a token that is a key of the account that consented; tools there take no x402 payment.
- Responses are signed and carry provenance, so an agent can keep a verifiable record of what it read and paid for.
- There is no per-agent delegated permission model beyond the wallet or key. Sirenic reads registers; it does not act on anyone's behalf.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| REST API | `GET https://api.sirenic.eu/v1/...` |
| OpenAPI | https://api.sirenic.eu/openapi.json (OpenAPI 3.1.0) |
| x402 | v2 `exact`, USDC or EURC on Base (`eip155:8453`); manifest https://api.sirenic.eu/.well-known/x402.json |
| Remote MCP | https://api.sirenic.eu/mcp (Streamable HTTP) |
| Local MCP | `npx -y sirenic-mcp` |
| A2A | https://api.sirenic.eu/a2a (JSON-RPC, a2a-x402 extension) |
| Agent documents | https://api.sirenic.eu/auth.md, https://api.sirenic.eu/llms.txt, https://api.sirenic.eu/llms-full.txt |
| Agent Skills | https://api.sirenic.eu/.well-known/agent-skills/sirenic-company-data/SKILL.md |

---

## Human-in-the-Loop Support

On the x402 path, no person creates a key, signs in, or approves each call. Spending is bounded by the agent's wallet and the x402 client or local MCP caps. A person is needed only for the optional API key, which is created by email and magic link, and for the OAuth consent on the assistant connector. Downloading some registry filings (`type=actes`) needs an API key.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Register open-data APIs (INSEE Sirene, INPI RNE, BODACC)** | Separate sources with separate shapes and terms. No per-call price an agent can pay on its own, no signed response or citation, and no MCP or A2A surface. |
| **Subscription company-data APIs** | A person opens an account and manages a contract or subscription. There is no no-account pay-per-call door for an agent. |

---

## Use Cases

- **Resolve a counterparty** — turn a name into a SIREN for free, then buy the official profile for $0.01 over x402.
- **Run a KYB check before signing** — buy the KYB file, default-risk score and sanctions screening, and quote the returned citation.
- **Build a prospect list** — query the French register by activity, area and size, paying per page.
- **Watch a company** — create a watchlist and receive signed webhooks when the company changes.
