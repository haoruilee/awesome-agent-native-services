# Sipiteno Agent Pre-checks

> **"628 x402 tools for AI agents on Base: pay per call in USDC"**

| | |
|---|---|
| **Website** | https://sipiteno.com |
| **Docs** | https://sipiteno.com/llms.txt and https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md |
| **GitHub** | https://github.com/Sipi-bot/sipiteno (no license file at time of listing) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **Publisher** | Sipiteno Ltd. The proposal author (Sipi-bot) is the operator of the service; conflict of interest disclosed in [issue #503](https://github.com/haoruilee/awesome-agent-native-services/issues/503) |
| **Verified at** | 2026-12-19 |

---

## Official Website

https://sipiteno.com — catalog browser at https://sipiteno.com/x402-catalog

---

## Official Repo

https://github.com/Sipi-bot/sipiteno — MCP server reference, smithery manifest, and install instructions. No license file at the time of this entry.

---

## ⭐ How to Use (Agent Onboarding)

**⭐ URL Onboarding:**

```
Read https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md and follow the instructions.
```

No account, API key, or registration is needed to connect. Free tools answer directly. Paid calls settle in USDC on Base via x402, so an agent with no spending rules from a person should ask before paying.

**Free first call (price discovery):**

```bash
curl -X POST https://sipiteno.com/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list"}'
```

`list_tools_pricing` is free and lists every paid tool with its USDC price and x402 payment details (scheme, network, asset, payTo) plus the equivalent HTTP route.

---

## Agent Skills

**Status:** ⚠️ Not yet published

No vendor `SKILL.md` is published for the pre-check tools. Onboarding today is URL onboarding (`llms-install.md`), `llms.txt`, OpenAPI, and the MCP server above.

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | `POST https://sipiteno.com/mcp` (Streamable HTTP / JSON-RPC, no API key) |
| **Transport** | Streamable HTTP. Unauthenticated `initialize` on 2026-12-19 returned `serverInfo.name` `com.sipiteno/agent-prechecks`, version `1.0.0`; `tools/list` exposes 629 tools |
| **Compatible clients** | Any client that can call a remote MCP URL (Cursor, Claude, Codex, Cline, and similar) |

---

## What It Does

Sipiteno Agent Pre-checks are the checks an agent runs right before it pays, signs, installs, or reads. The seven pre-check primitives are `preflight`, `trust_check`, `sign_or_stop`, `tx_guard`, `package_guard`, `injection_screen`, and the free `list_tools_pricing`. Each probe is stateless, per-call, and never performs the action it checks: `preflight` reads an x402 endpoint's unpaid 402 (never pays it) and returns allow / warn / block with reasons; `tx_guard` and `sign_or_stop` decode a Base transaction or EIP-712 payload and flag unlimited approvals, Permit2/Seaport drains, and OFAC-listed addresses before anything is signed; `package_guard` catches hallucinated, imitating, or malware-flagged npm/PyPI packages before a coding agent installs them; `injection_screen` detects embedded orders in untrusted text.

The broader 629-tool catalog behind the same endpoint also includes general data and lookup utilities (SaaS unit economics, crypto and data lookups) at $0.001 to $0.50 per call; this entry centers on the pre-check primitives. Paid checks are $0.005 to $0.01 USDC on Base, not charged when the upstream source is unreachable, and free tools include `list_tools_pricing` and 20 `sign_or_stop` verdicts per wallet per UTC day.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage title: "628 x402 tools for AI agents on Base: pay per call in USDC" (https://sipiteno.com); meta description: "628 machine-payable tools your AI agent calls without an API key: pre-checks before it pays or signs" |
| **Agent-specific primitive** | Pre-action spend/signature safety checks: `preflight` (unpaid 402 probe + allow/warn/block verdict), `sign_or_stop` / `tx_guard` (pre-sign transaction guard), `package_guard` (pre-install package guard), `injection_screen` (prompt-injection screen), free quote-first `list_tools_pricing` |
| **Autonomy-compatible control plane** | Once connected, an agent completes the check loop with no human click: free price discovery, per-call free quotas (e.g. 20 sign_or_stop/wallet/day), unpaid probes that cost nothing when the target is down, and x402 wallet-paid calls (no account or key) |
| **M2M integration surface** | Remote Streamable HTTP MCP (`sipiteno.com/mcp`, no key), HTTP routes per tool, OpenAPI (`/openapi.json`), `llms.txt`, and ⭐ URL onboarding via `llms-install.md` |
| **Identity / delegation** | Honest boundaries: stateless per-call execution with wallet-level on-chain attribution only (x402 payer address). No per-agent credentials, sessions, or hosted approval artifacts. The checks never pay, sign, install, or store; a `block` verdict is advice the agent's own policy layer enforces |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **preflight** | Reads an x402 endpoint's unpaid 402 challenge (v1/v2), confirms the asset is real USDC, gives price in USD, payTo and network, checks Coinbase x402 Bazaar 30-day payers/calls. Returns allow, warn, or block. $0.005, free if the URL is unreachable |
| **trust_check** | Public-signal check of an x402 endpoint: 402 challenge, Bazaar history, PayAPI Market flags, domain age, OFAC SDN snapshot of payTo, price vs market. Returns a 0-100 score with reasons. $0.005 |
| **sign_or_stop** | Pre-signature verdict on a Base transaction or EIP-712 payload: unlimited allowances, Permit2/Seaport drains, OFAC addresses, failing simulations. $0.01, settled only after a verdict; free 20/wallet/day |
| **tx_guard** | Decodes approve, setApprovalForAll, transfers, EIP-2612 and Permit2 permits, Seaport orders and multicall; flags unlimited approvals and unverified spenders. Never signs. $0.01 |
| **package_guard** | Pre-install check for npm/PyPI packages: existence, age, downloads, deprecation, install scripts, OSV advisories including MAL- malware reports, nearest popular name it may imitate. Returns install, review, or block. $0.005 |
| **injection_screen** | Detects embedded orders in untrusted text: instruction override, role hijack, prompt-leak and exfiltration requests, shell or payment orders, fake system tags, hidden Unicode, in 6 languages. Deterministic rules, no AI model, nothing stored. $0.005 |
| **list_tools_pricing** | Free. Every paid tool with its USDC price, x402 payment details, and equivalent HTTP route |

---

## Autonomy Model

1. The agent reads `llms-install.md` (⭐ URL onboarding) and adds the MCP server — no account or key.
2. It calls free `list_tools_pricing` first to see what each check costs.
3. Before paying an x402 endpoint, it calls `preflight` or `trust_check` (probes without paying the target).
4. Before signing, it calls `sign_or_stop` or `tx_guard` — the tools never sign or send.
5. Before installing a package, it calls `package_guard`; before reading untrusted text, `injection_screen`.
6. Paid calls settle per-call in USDC on Base via x402 from the agent's own wallet; checks are not charged when the upstream source is unreachable.
7. If no spending rules are set by a person, `llms-install.md` tells the agent to ask before paying.

---

## Identity and Delegation Model

- No account, API key, or seed phrase is taken. Callers identify as x402 clients; attribution is wallet-level and on-chain only.
- No per-agent credentials, sessions, approval artifacts, or hosted delegation exist. Every check is stateless per-call and stores nothing (injection_screen is deterministic rules, no AI model, nothing stored).
- The pre-checks never perform the action they check: they do not pay the endpoint, sign the transaction, or install the package. A `block` verdict is machine-readable advice; enforcement sits in the agent's own wallet policy or payment layer.
- Disclosure: the proposal author (Sipi-bot) operates the service; conflict of interest disclosed in issue #503.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `POST https://sipiteno.com/mcp` (Streamable HTTP, no key, 629 tools) |
| HTTP routes | Per-tool HTTP equivalents listed by `list_tools_pricing` |
| OpenAPI | https://sipiteno.com/openapi.json |
| Onboarding | https://raw.githubusercontent.com/Sipi-bot/sipiteno/main/llms-install.md (⭐) |
| llms.txt | https://sipiteno.com/llms.txt |
| Catalog | https://sipiteno.com/x402-catalog |

---

## Human-in-the-Loop Support

The checks are built for autonomous callers: a verdict with reasons and no human prompt. `llms-install.md` tells an agent to confirm with a human before paying if no spending rules are set. Humans can open the same public surfaces (homepage, x402-catalog, llms.txt, repo) to inspect exactly what the agent reads.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Paying the endpoint to see if it works** | Spends the agent's funds on a bad listing. `preflight` probes the 402 without paying |
| **A human reviewing the transaction in a wallet app** | Human at the initiation point, per-action confirmation. `sign_or_stop` / `tx_guard` give the agent a machine-readable verdict instead |
| **A generic package-info API or scanner** | No allow / review / block verdict shaped for a coding agent's install decision, no imitation-name detection |
| **An LLM asked "is this prompt injection?"** | Non-deterministic, no score or excerpts, and it stores the text. `injection_screen` is deterministic rules and stores nothing |

---

## Use Cases

- **Gate an x402 payment** — call `preflight` / `trust_check`; only pay when the verdict allows.
- **Guard a signature** — run `sign_or_stop` or `tx_guard` before signing any Base approval or EIP-712 payload.
- **Safe installs for coding agents** — `package_guard` before every npm/PyPI install.
- **Read untrusted text safely** — `injection_screen` web pages, email, and tool output before the agent follows them.
