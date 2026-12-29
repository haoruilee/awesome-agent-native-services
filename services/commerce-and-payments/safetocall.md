# SafeToCall

> **"SafeToCall checks a token or contract before an AI agent sends money to it"**

| | |
|---|---|
| **Website** | https://safetocall.xyz |
| **Docs** | https://safetocall.xyz/docs |
| **GitHub** | https://github.com/AvrahamAdvisory/safetocall-mcp (MCP client package, MIT) and https://github.com/safetocall/skills (Agent Skill, MIT) |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | MIT for the client package and the skill. The hosted checking engine is closed source |
| **URL onboarding** | ⭐ Read https://safetocall.xyz/llms.txt and follow the instructions for the free, zero-signup check over remote MCP. Paid HTTP x402 routes require an already authorized Base Mainnet USDC wallet and budget; an agent without spending rules should ask its operator before paying. |
| **Publisher** | This page was submitted by the publisher of SafeToCall. The proposal in [issue #622](https://github.com/haoruilee/awesome-agent-native-services/issues/622) came from the same `AvrahamAdvisory` account, and payments for paid checks go to the publisher. Terms: https://safetocall.xyz/terms |
| **Verified at** | 2026-12-29 |
| **Latest-month signal** | Checked by the publisher on 2026-12-29 after 06:12 UTC: the homepage, [`/llms.txt`](https://safetocall.xyz/llms.txt), [`/openapi.json`](https://safetocall.xyz/openapi.json), [`/.well-known/x402`](https://safetocall.xyz/.well-known/x402), [`/.well-known/agent-card.json`](https://safetocall.xyz/.well-known/agent-card.json) and [`/accuracy`](https://safetocall.xyz/accuracy) returned HTTP 200. Unauthenticated MCP `initialize` on `POST /mcp` returned `serverInfo` `safetocall` `0.1.1`, and `tools/list` returned 1 tool. The newest [changelog](https://safetocall.xyz/changelog) entry is dated 2026-12-29 |

---

## Official Website

https://safetocall.xyz

Agent pages: https://safetocall.xyz/llms.txt, https://safetocall.xyz/openapi.json, https://safetocall.xyz/.well-known/x402, https://safetocall.xyz/.well-known/agent-card.json. Measured results and known misses: https://safetocall.xyz/accuracy

---

## Official Repo

https://github.com/AvrahamAdvisory/safetocall-mcp — MIT, the stdio MCP client package and install notes.

https://github.com/safetocall/skills — MIT, the Agent Skill.

These repositories hold client code. The checking engine runs as a hosted service and its source is not published.

---

## ⭐ How to Use (Agent Onboarding)

**⭐ URL Onboarding:**

```
Read https://safetocall.xyz/llms.txt and follow the instructions to check a contract before you send to it.
```

The check over remote MCP is free and needs no account, API key or sign-up. It is limited to 10 checks per minute and 30 per day per IP address, and 500 per day in total.

Paid HTTP routes are priced per call in USDC on Base Mainnet over x402 ($0.02 for a cached answer, $0.05 for a fresh check) and require an already authorized Base Mainnet USDC wallet and budget. The 402 response states the price before payment. An agent without spending rules from its operator should ask the operator before paying. The Agent Skill gives the same instruction for paying and for creating a key.

**MCP (client configuration; other clients at https://safetocall.xyz/connect):**

```json
{ "mcpServers": { "safetocall": { "type": "streamableHttp", "url": "https://safetocall.xyz/mcp" } } }
```

**Coding-time Skill:**

```
npx skills add safetocall/skills
```

**One free check with plain HTTP (JSON-RPC to the MCP endpoint):**

```bash
curl -s -X POST https://safetocall.xyz/mcp \
  -H 'content-type: application/json' \
  -H 'accept: application/json, text/event-stream' \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"check_contract_before_send","arguments":{"chain_id":8453,"address":"0x833589fCD6eDb6E08f4c7C32D4f71b54bdA02913"}}}'
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add safetocall/skills
```

| Skill | What It Teaches the Agent |
|---|---|
| `safetocall` | When to run the check before an EVM transaction, how to call it, what to do with each verdict, and to ask the user before creating a key or paying |

Source: [`skills/safetocall/SKILL.md`](https://github.com/safetocall/skills/blob/main/skills/safetocall/SKILL.md).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `POST https://safetocall.xyz/mcp` (remote, no API key needed) |
| **MCP Repo** | https://github.com/AvrahamAdvisory/safetocall-mcp |
| **Transport** | Streamable HTTP. Unauthenticated `initialize` on 2026-12-29 returned `serverInfo.name` `safetocall`, version `0.1.1` |
| **Tools** | 1 (`tools/list`, 2026-12-29): `check_contract_before_send(chain_id, address)`, annotated `readOnlyHint: true` |
| **Free answer** | Condensed: verdict, reason, `not_checked[]` and short unknowns. The full facts and evidence links are in the answer of the HTTP routes, paid over x402 or called with an API key (see [Protocol Surface](#protocol-surface)) |
| **stdio package** | PyPI [`safetocall-mcp`](https://pypi.org/project/safetocall-mcp/) (MIT). It calls the paid HTTP API; with no payment settings it makes no payment and returns the 402 details as data |
| **Registry** | Official MCP Registry name `xyz.safetocall/safetocall`; server card at https://safetocall.xyz/.well-known/mcp/server-card.json |
| **Compatible Clients** | Clients that support remote Streamable HTTP MCP servers; setup notes at https://safetocall.xyz/connect |

---

## What It Does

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

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "AI agents that move money ask SafeToCall to check a token or contract before they send." — page description of https://safetocall.xyz. https://safetocall.xyz/llms.txt has a section "When to call SafeToCall" written for agents |
| **Agent-specific primitive** | A check placed between "the agent decided" and "the wallet signs": one chain id and one address in, a machine-readable verdict, reason and `not_checked[]` out. The full answer adds `next_actions[]`, such as `do_not_send`, `ask_human` and `retry_later` |
| **Autonomy-compatible control plane** | The free MCP check needs no account and no human step, and is rate limited. Paid calls use x402, and the 402 states the price before payment. Spending rules stay with the agent's operator |
| **M2M integration surface** | Remote MCP (Streamable HTTP), HTTP API with OpenAPI 3.1, x402 v2, A2A JSON-RPC, `llms.txt`, an Agent Skill, npm and PyPI packages |
| **Identity / delegation** | No per-agent identity. Free MCP and A2A calls need no account and are limited per IP address; calls to the paid HTTP routes are tied to the paying wallet, a signing address or an API key. Answers are advisory and signed by the service key; SafeToCall holds no user keys and does not enforce the verdict |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Pre-send check** | MCP `check_contract_before_send(chain_id, address)`, or `GET /v1/check?chain_id=..&address=..` (paid) |
| **Verdict** | `no_flags_found`, `caution` or `stop`, with a reason in words. The grouped rules are at https://safetocall.xyz/docs#rules |
| **`not_checked[]`** | The list of what this answer did not look at. It is in every answer and is never empty |
| **Change and control facts** | Recent upgrade, queued timelock change with the time it can execute, and who can change the contract, when readable |
| **Changed-since check** | `GET /v1/changed-since/{chain_id}/{address}?since=..` (paid) answers `true`, `false` or `"unknown"` for a contract the agent approved earlier |
| **Signed answer** | EIP-191 signature by the service key. `POST /v1/verify` (free) checks that an answer came from SafeToCall and that its verdict and facts were not edited |

---

## Autonomy Model

1. The agent reads https://safetocall.xyz/llms.txt, or connects the MCP server or the A2A endpoint.
2. Before a swap, an approval or a deposit, it sends the chain id and the address of the token, spender or contract.
3. It receives `no_flags_found`, `caution` or `stop`, a reason and `not_checked[]`.
4. On `stop` the documented instruction is not to send. On `caution` it is to ask the user, or to send inside limits that the user set in advance. On `no_flags_found` the agent may continue after reading `not_checked[]`; a free `no_flags_found` that mentions issuer powers is to be treated as a `caution` until the full answer has been read.
5. With `complete: false` the agent calls again with the same address. An error or a timeout is not a verdict, and the documented instruction is not to send and to ask the user.
6. If the agent needs the full facts and evidence links, it can call the paid route over x402 when it has an authorized wallet and budget, or use an API key that its operator approved. Without spending rules it asks its operator before paying.

The wallet, the agent host or installed client code applies the result.

---

## Identity and Delegation Model

- There is no per-agent identity. Free MCP and A2A calls need no account and carry no agent identity; their limits are counted per IP address.
- Calls to the paid HTTP routes are tied to the paying x402 wallet, to a signing address (5 free calls a day) or to an API key (a free developer key or a prepaid check pack).
- The owner of a paid key can create sub-keys, for example one per agent, with limits on checks and separate usage counts. A sub-key is a billing label and does not prove which agent is calling. Its limits count checks, not money.
- SafeToCall holds no user keys, and the remote check never needs a private key or a seed phrase. An x402 payment is signed on the caller's side.
- Audit trail: the caller can keep the signed answer as a record of what was checked and when. SafeToCall offers no hosted per-agent history of queries or answers. What the service itself logs, and for how long, is listed at https://safetocall.xyz/about.
- Disclosure: this entry was submitted by the publisher of SafeToCall (see [issue #622](https://github.com/haoruilee/awesome-agent-native-services/issues/622)).

---

## Protocol Surface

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

## Human-in-the-Loop Support

No human step is needed for the free check. `caution` is the point where a person comes in: the documented instruction is to show the reason and ask, or to stay inside limits the user set in advance. SafeToCall has no approval screen of its own, so the question is asked by the agent or its host. Paid routes spend USDC, so an agent without spending rules should ask its operator before paying.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Block explorer** | Its pages are made for people. The reader has to find the proxy, the timelock and the queued call and put them together, and nothing says what was left unread |
| **Generic JSON-RPC node** | Returns raw storage, logs and call results. The caller has to know which reads matter and how to interpret them; there is no verdict, reason or `not_checked[]` |
| **Address allowlist** | Keys on the address. The code behind a proxy address can be replaced while the address stays the same |

---

## Use Cases

- **Before a swap** — check a token for owner powers and, on Ethereum, Base and Arbitrum, for a sell that fails or is heavily taxed in simulation.
- **Before an approval** — check the spender for a recent upgrade, a queued change and who can change it.
- **Before a deposit** — see whether a timelock change is queued against the contract and when it can execute.
- **Returning to a contract approved earlier** — ask whether it changed since that time (paid route).
- **Keeping a record** — store the signed answer so that the operator can check later what was answered and when.
