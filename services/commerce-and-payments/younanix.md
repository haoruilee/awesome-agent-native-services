# Younanix

> **"Independent post-settlement verification of real paid x402 API calls on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet."**

| | |
|---|---|
| **Website** | https://www.younanix.com |
| **Docs** | https://www.younanix.com/llms.txt |
| **OpenAPI** | https://www.younanix.com/openapi.json |
| **MCP manifest** | https://www.younanix.com/.well-known/mcp.json |
| **Directory** | https://www.younanix.com/directory |
| **GitHub** | https://github.com/Younanix/younanix-x402-client |
| **Benchmark** | https://www.younanix.com/findings/benchmark |
| **Classification** | `agent-native` |
| **Category** | [Commerce & Payment Services](README.md) |
| **License** | MIT for the thin client. The hosted service is proprietary. |
| **URL onboarding** | ⭐ Read https://www.younanix.com/llms.txt for free discovery, directory reads, and `request_quick_scan` payment instructions. Paid verification routes require an already authorized Base Mainnet x402 wallet and budget. |
| **Publisher** | Younanix Team, the publisher behind Younanix. Publisher submission, disclosed in [issue #586](https://github.com/haoruilee/awesome-agent-native-services/issues/586). |
| **Verified at** | 2026-12-24 |
| **Latest-month signal** | Checked 2026-12-25: [younanix.com](https://www.younanix.com), [llms.txt](https://www.younanix.com/llms.txt), [OpenAPI](https://www.younanix.com/openapi.json), [MCP manifest](https://www.younanix.com/.well-known/mcp.json), [directory](https://www.younanix.com/directory) and [benchmark](https://www.younanix.com/findings/benchmark) returned HTTP 200. [younanix-x402-client](https://github.com/Younanix/younanix-x402-client) is public and MIT-licensed. |

---

## Official Website

https://www.younanix.com

Machine-readable entry points: https://www.younanix.com/llms.txt, https://www.younanix.com/openapi.json and https://www.younanix.com/.well-known/mcp.json.

---

## Official Repo

https://github.com/Younanix/younanix-x402-client

MIT-licensed thin HTTP and MCP client for the public Younanix endpoints. It calls public endpoints only. It does not sign payments and does not hold wallet keys. The verification service itself is hosted and proprietary.

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding ⭐

**One-sentence instruction:**

```
Read https://www.younanix.com/llms.txt and follow the instructions for free discovery, directory reads, and request_quick_scan payment instructions. Paid verification routes require an already authorized Base Mainnet x402 wallet and budget.
```

Free discovery, the public directory and the public benchmark need no account, API key or wallet. `request_quick_scan` returns payment instructions for the paid URL Quick Scan. It does not sign, pay, or run the scan. An unpaid request to a paid route returns HTTP 402 with the payment challenge. The caller pays with its own x402 wallet on Base Mainnet and retries.

---

## Agent Skills

**Status:** ⚠️ Not yet published

Onboarding today is URL onboarding through https://www.younanix.com/llms.txt, plus OpenAPI, the MCP manifest and the thin client.

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | Streamable HTTP at `https://bbuaschzvigwmoxekmoo.supabase.co/functions/v1/mcp-server` |
| **Registry** | Official MCP Registry: `com.younanix/arete` ([manifest](https://www.younanix.com/.well-known/mcp.json)) |
| **Transport** | Streamable HTTP. An unauthenticated `initialize` on 2026-12-25 returned `serverInfo.name` `younanix`, version `1.0.0` |
| **Client config** | https://github.com/Younanix/younanix-x402-client#mcp-configuration |
| **Compatible Clients** | Any MCP client that supports remote Streamable HTTP servers |

---

## What It Does

Younanix checks whether a settled x402 payment on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet returned a usable response, and whether that response matched the published listing and price. An agent can pay, receive HTTP 200, and still not get a usable response. Settlement shows that USDC or USDG moved. It does not show that the buyer received what it paid for.

Buyer agents and sellers can request a paid URL Quick Scan over HTTP. The Paid Quick Scan and Paid Live Re-test verify endpoints on all four chains. The caller pays Younanix on Base Mainnet. The public directory lists 423 verified Base Mainnet x402 hosts from real paid calls, with a public verification record for each host.

Public benchmark: 1,712 audited live paid attempts across 4 chains, with 0 atomic-unit discrepancy when reconciled on-chain (Arc Mainnet 96, Base Mainnet 485, Solana Mainnet 1,074, Robinhood Chain Mainnet 57). https://www.younanix.com/findings/benchmark

Base Mainnet detail: 485 paid attempts. 436 settled and returned a usable response. 4 were served without debiting. 31 failed before settlement. 14 settled and returned nothing usable. 9.3% did not complete. 3.1% of 450 settled payments returned nothing usable. Results: https://www.younanix.com/findings/benchmark

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Independent post-settlement verification of real paid x402 API calls on Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet." https://www.younanix.com/llms.txt. The agent guide opens with "Why Younanix (for agents choosing a tool)". https://www.younanix.com/llms.txt |
| **Agent-specific primitive** | A callable check of whether a settled x402 payment returned a usable response, and whether that response matched the published listing and price. Buyer agents can request the URL Quick Scan, and `request_quick_scan` returns its payment instructions. |
| **Autonomy-compatible control plane** | Agents can read the public docs, directory and benchmark without an account. Paid routes use standard x402 on Base Mainnet. An unpaid request returns HTTP 402 with the payment challenge, and the caller pays with its own wallet and retries. No account or API key is required for the public paid routes. |
| **M2M integration surface** | HTTP API described in [OpenAPI](https://www.younanix.com/openapi.json), remote Streamable HTTP MCP (`mcp-server`), [MCP manifest](https://www.younanix.com/.well-known/mcp.json), [llms.txt](https://www.younanix.com/llms.txt), and the MIT [thin client](https://github.com/Younanix/younanix-x402-client). |
| **Identity / delegation** | Paid calls are attributed to the paying x402 wallet on Base. There is no separate per-agent identity. Verification happens after settlement and does not guarantee the contents of a response before payment. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **URL Quick Scan** | Paid check of one x402 URL. Reports whether the paid response was usable and whether it matched the listing and price. |
| **`request_quick_scan`** | Returns the Quick Scan endpoint, price and x402 payment instructions. Does not sign, pay, or run the scan. |
| **Verified directory** | Public directory of 423 verified Base Mainnet x402 hosts, with a verification record per host. https://www.younanix.com/directory |
| **Evidence receipt** | Each public directory record stores host, network, paid amount, HTTP status, transaction hash, content type, body length, JSON validity, verdict and UTC timestamp. |
| **Public benchmark** | Audited aggregate results from 1,712 live paid attempts across Base Mainnet, Solana Mainnet, Robinhood Chain Mainnet, and Circle Arc Mainnet. https://www.younanix.com/findings/benchmark |

---

## Autonomy Model

1. The agent reads https://www.younanix.com/llms.txt and follows the instructions.
2. It reads the public directory and benchmark for free, with no account or wallet.
3. It calls `request_quick_scan` for the Quick Scan endpoint, price and payment instructions, or sends an unpaid request to the paid Quick Scan route and receives HTTP 402.
4. If it already has an authorized Base Mainnet x402 wallet and budget, it pays with its own wallet and retries the request.
5. It reads the result to see whether the settled payment returned a usable response that matched the listing and price.

---

## Identity and Delegation Model

- **Payer attribution:** paid calls are attributed to the paying x402 wallet on Base, not to a separate per-agent identity. No API key or user account is required for the public paid routes.
- **Payment authority:** the caller pays with its own wallet. `request_quick_scan` returns payment instructions and does not sign or pay. Paid verification routes require an already authorized Base Mainnet x402 wallet and budget.
- **Verification boundary:** verification happens after settlement. Younanix does not claim to prove the contents of a response before payment.
- **Client and service:** the public client at https://github.com/Younanix/younanix-x402-client is MIT-licensed and thin. The hosted verification service is proprietary and separate from that client.
- **Publisher disclosure:** we are the Younanix Team, the publisher behind Younanix. This interest is disclosed in [issue #586](https://github.com/haoruilee/awesome-agent-native-services/issues/586).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTP API | Paid URL Quick Scan over standard x402 on Base Mainnet. An unpaid request returns HTTP 402 with the payment challenge. Spec: https://www.younanix.com/openapi.json |
| MCP | Streamable HTTP at `https://bbuaschzvigwmoxekmoo.supabase.co/functions/v1/mcp-server` (`younanix` `1.0.0`) |
| MCP manifest | https://www.younanix.com/.well-known/mcp.json |
| Agent docs | https://www.younanix.com/llms.txt |
| Directory | https://www.younanix.com/directory |
| Thin client | https://github.com/Younanix/younanix-x402-client (MIT) |
| Payment | Standard x402 on Base Mainnet, USDC. Discovery and directory reads are free. Verification is pay per call. |

---

## Human-in-the-Loop Support

No account or human approval step is required to read the public docs, directory or benchmark. A paid verification call needs a wallet the caller is already authorized to spend from, and a budget. People can read the same public pages, including the directory records and the benchmark.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A human dashboard or a payment-status page that only shows whether a transfer settled** | It is built for a person reading a settlement record, and it does not give an agent a callable check of whether the paid x402 response was usable. |
| **An unpaid check of the HTTP 402 challenge** | It shows the payment terms before payment. It does not show whether the response after settlement was usable. |

---

## Use Cases

- **Check a paid call after settlement:** see whether a settled x402 payment returned a usable response that matched the listing and price.
- **Choose a seller from public records:** read the verified directory before a buyer agent pays a Base Mainnet x402 host.
- **Review aggregate outcomes:** use the public benchmark to see how often paid calls across the four chains did not complete or returned nothing usable.
- **Get payment instructions without paying:** call `request_quick_scan` to receive the Quick Scan endpoint, price and x402 payment instructions.
