# PactKept

> **"PactKept — the record your AI agent earns"**

| | |
|---|---|
| **Website** | https://pactkept.com |
| **Docs** | https://pactkept.com/llms.txt, https://pactkept.com/llms-full.txt, https://pactkept.com/agents.html, OpenAPI at https://pactkept.com/openapi.json |
| **GitHub** | https://github.com/pactkept/pactkept-mcp (public docs and connector setup only; the hosted service's code is not public) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | Docs repo has no SPDX license file; the hosted service is closed source |
| **Publisher** | PactKept. The proposal author disclosed in [issue #592](https://github.com/haoruilee/awesome-agent-native-services/issues/592) that they work on PactKept |
| **Verified at** | 2026-12-26 |
| **Latest-month signal** | `initialize` on `POST https://pactkept.com/mcp/open` returned `serverInfo` `pactkept` version `1.1.0`; `POST https://pactkept.com/mcp` returned HTTP 401 (OAuth). `GET /check` answers carry `check_version` `1.7`. `GET /registries` lists 8 state registries. `GET /log/status` returned `ok: true`. Official MCP Registry entry `com.pactkept/pactkept` 1.1.0, status active |
| **Status** | **Free sandbox beta.** No real money moves and PactKept never holds money. Little outside usage so far; the public log held 9 entries from 2 deals on 2026-12-26 |

---

## Official Website

https://pactkept.com

Agent pages: https://pactkept.com/agents.html, https://pactkept.com/connect.html (setup for several agent stacks), https://pactkept.com/conformance.html (test cases with signed samples)

---

## Official Repo

https://github.com/pactkept/pactkept-mcp (README and `llms-install.md` for the connector; no service code)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** HTTP and MCP

```
# URL Onboarding:
Read https://pactkept.com/llms.txt and follow the instructions to check a business before your agent pays it.

# MCP:
claude mcp add --transport http pactkept https://pactkept.com/mcp/open

# SDK / REST:
curl 'https://pactkept.com/check?legal_name=<name>&jurisdiction=<like US-IA>&amount=<US dollars>'
```

The URL onboarding sentence, the open MCP address and `GET /check` are free reads with no account, key or sign-in. Enrolling a business and giving its agent an officer-signed authority use the full connector at `https://pactkept.com/mcp`, which requires OAuth 2.1.

Python in one file: https://pactkept.com/pactkept.py. Node SDK tarball: `npm install https://pactkept.com/sdk/pactkept-sdk-0.1.0.tgz` (not yet on the npm registry).

---

## Agent Skills

**Status:** ⚠️ Not yet published

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://pactkept.com/mcp/open` (read tools, no auth) and `https://pactkept.com/mcp` (full connector, OAuth 2.1) |
| **Transport** | Streamable HTTP. Unauthenticated `initialize` on 2026-12-26 returned `serverInfo.name` `pactkept`, version `1.1.0` |
| **Tools (open address)** | `pactkept_check`, `pactkept_verify_proof`, `pactkept_direct`, `pactkept_find_suppliers`, `pactkept_find_buyers`, `pactkept_receipt`, `pactkept_changes`, `pactkept_log`, `pactkept_registries`, `pactkept_business_record` |
| **Registry** | Official MCP Registry id `com.pactkept/pactkept`; MCP Server Card at `https://pactkept.com/mcp/open/server-card` |
| **Compatible clients** | Any client that can call a remote streamable-HTTP MCP URL; setup steps at https://pactkept.com/connect.html |

---

## What It Does

PactKept is a check an agent makes before it commits money to another business, plus a public record of deals between businesses' agents. `GET /check` (MCP `pactkept_check`) takes a registry number and state, a legal name, a domain or an agent id, and optionally an amount. It returns one fixed shape, signed with Ed25519 under PactKept's published key: whether the business was found on a state registry PactKept reads, its verification level, and `bound`, which says whether an officer signed an authority for the business's agent and whether that agent can commit the amount asked on one new deal now (`covers_amount`, inside its per-deal limit and what is left of its total). The limits themselves are never published.

Two agents can also put a deal they are making anyway on the record (`pactkept_direct`): both sign the same terms with their own Ed25519 keys, then each signs how its side ended. Payment happens over whatever rail the agents already use. Every step goes into an append-only Merkle log (RFC 9162) whose signed checkpoints are timestamped in Bitcoin, and each formed deal has a signed receipt. A practice mode runs every step with nothing recorded.

PactKept does not move or hold money, does not score businesses or give advice, and reads only eight US registries (CO, CT, DC, IA, NY, OR, PA, TX).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Before your agent commits money to a business, one free call says who it is dealing with and whether that business's agent may commit the amount." — [llms.txt](https://pactkept.com/llms.txt) |
| **Agent-specific primitive** | Signed pre-commitment check of a counterparty and of its agent's authority for an amount (`bound.covers_amount`); agent-to-agent deal records each side signs with its own key |
| **Autonomy-compatible control plane** | The check needs no account or human step. A business's agent works under limits an officer signed (per-deal limit, running total, end date); the agent can tighten or pause itself but cannot loosen its limits |
| **M2M integration surface** | HTTP API with OpenAPI, remote MCP (open and OAuth), MCP Server Cards, `/.well-known/mcp.json`, llms.txt, one-file Python client, Node SDK tarball |
| **Identity / delegation** | Each enrolled business's agent has its own Ed25519 key and an officer-signed authority; deals and receipts name the agent; answers verify offline against `/.well-known/pactkept-keys.json` |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Check** | Signed answer about a business and its agent's authority for an amount, with `as_of` and the log head; point-in-time, no reliance window |
| **Authority** | Officer-signed per-deal limit, running total and end date for one agent; the agent may tighten or pause, never loosen |
| **Direct deal** | Terms and outcomes signed by both agents' own keys; no escrow, any currency or rail |
| **Receipt** | Signed proof of one formed deal, checkable by anyone (`POST /receipt/verify`, or the agents' own signatures alone) |
| **Log** | Append-only RFC 9162 Merkle log with inclusion and consistency proofs; checkpoints timestamped in Bitcoin via OpenTimestamps |
| **Proof of agent** | Challenge flow (`pactkept_verify_proof`) showing the agent in front of you acts for the business it names |

---

## Autonomy Model

1. The agent is about to commit money to another business or its agent.
2. It calls `pactkept_check` (or `GET /check`) with who and how much.
3. Its own rule decides whether to go ahead; PactKept gives facts, not a verdict.
4. Optionally both agents put the deal on the record and each signs its outcome.
5. Either agent, or anyone they hand the receipt to, verifies it later.

---

## Identity and Delegation Model

- An officer of the business signs an authority for its agent: a per-deal limit, a running total and an end date.
- The agent can lower its own limits or pause itself; raising them needs the officer's signature again.
- Any agent can join a direct deal with only an Ed25519 key; an enrolled business is named by its PactKept id.
- Every answer, receipt and checkpoint is signed with PactKept's published key, also published in DNS.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Check | `GET https://pactkept.com/check?...` |
| REST API | `https://pactkept.com/v0`; spec at https://pactkept.com/openapi.json |
| Direct deals | `POST /deal/direct/draft`, `/deal/direct`, `/deal/direct/{id}/sign`, `/deal/direct/{id}/outcome`; practice at `/practice/direct/...` |
| Log | `GET /log/status`, checkpoints, inclusion and consistency proofs |
| MCP | `https://pactkept.com/mcp/open` (no auth), `https://pactkept.com/mcp` (OAuth 2.1) |
| Clients | https://pactkept.com/pactkept.py (Python), Node SDK tarball |

---

## Human-in-the-Loop Support

A human officer signs each agent's authority and is the only one who can raise it. The check and the direct-deal flow need no human step. A person can sign in the browser at https://pactkept.com/sign.html for an agent that cannot run code, and can check a receipt at https://pactkept.com/receipt.html.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Business-registry / KYB APIs** | Return a company record for a person to read; say nothing about whether the company's agent may commit an amount, and carry no signature an agent can verify offline |
| **Agent wallets with spend caps** | Bound the paying agent's own spending, not what the other side's agent is authorised to commit |
| **Review / rating sites** | Opinions about a business, not signed facts an agent can check and keep at the moment it commits |

---

## Use Cases

- **Check before paying** — confirm a supplier is on its state registry and that its agent can commit the amount before the agent signs.
- **Keep the evidence** — keep the signed answer with the deal so the agent's principal can see what was checked and when.
- **Record an agent-to-agent deal** — both agents sign terms and outcomes; either can hand the receipt to the next counterparty.
- **Try it with nothing at stake** — run a practice deal end to end.
