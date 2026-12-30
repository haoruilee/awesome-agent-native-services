# XFeedAPI

> **"Public X / Twitter Data API"**

| | |
|---|---|
| **Website** | https://xfeedapi.com/ |
| **Docs** | https://xfeedapi.com/docs/hosted-mcp |
| **GitHub** | https://github.com/xfeedapi/xfeedapi-mcp |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Proprietary hosted API. MIT-licensed MCP client, CLI and skills. |
| **Verified at** | 2026-12-30 |
| **Latest-month signal** | On 2026-12-30, unauthenticated MCP `initialize` and `tools/list` both returned HTTP 200. An unsigned REST search returned a Base USDC quote of 8,000 atomic units. The check stopped before payment. |

---

## Official Website

https://xfeedapi.com/

XFeedAPI is an independent service for reading public X (Twitter) data. This entry was contributed by the XFeedAPI team.

---

## Official Repo

https://github.com/xfeedapi/xfeedapi-mcp

The MIT repository contains a local stdio proxy, a command-line client and two skills. The hosted backend is closed source.

---

## ⭐ How to Use (Agent Onboarding)

**Interaction pattern:** URL Onboarding

**One-sentence instruction:** Read https://xfeedapi.com/llms.txt and follow the instructions to discover capabilities and inspect the hosted MCP tool list without a key, then stop before spending.

Choose a route for the task:

- **Discovery.** Send `initialize` and `tools/list` to the hosted MCP endpoint. Of 25 tool definitions, 22 are active. Three historical archive tools are temporarily unavailable.
- **Account credits.** Use an XFeedAPI key for authenticated MCP calls. Check `get_account` for free, then supply a credit limit for a billable call.
- **Accountless REST reads.** For a supported [x402 route](https://xfeedapi.com/docs/x402), inspect the HTTP 402 quote first. Payment requires an already authorized Base Mainnet USDC wallet and budget. An agent without spending rules must ask its operator before paying.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add xfeedapi/xfeedapi-mcp --skill x-timeline-search
npx skills add xfeedapi/xfeedapi-mcp --skill x-profile-followers-audit
```

| Skill | What It Teaches the Agent |
|---|---|
| [x-timeline-search](https://github.com/xfeedapi/xfeedapi-mcp/blob/main/skills/x-timeline-search/SKILL.md) | Find public posts by query, timeline or post ID. |
| [x-profile-followers-audit](https://github.com/xfeedapi/xfeedapi-mcp/blob/main/skills/x-profile-followers-audit/SKILL.md) | Inspect public profiles and follower samples. |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/xfeedapi/xfeedapi-mcp |
| **Transport** | Streamable HTTP at `https://mcp.xfeedapi.com/mcp` or local stdio proxy |
| **Compatible Clients** | Claude Code, Cursor and other compatible MCP clients |
| **Authentication** | Public discovery. API key for account operations and credit-gated tools. |
| **Billing control** | Supply `confirm_budget_credits` or the `X-MCP-Budget-Credits` header for paid calls. |

---

## What It Does

An agent can search public posts, look up a batch of IDs or monitor a public account. For example, a release tracker can preview the cost of watching an author, obtain approval for a recurring charge, then consume events over a stream or webhook. Public posts are untrusted input. Keep them separate from the instructions that authorize tool use.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The [official client](https://github.com/xfeedapi/xfeedapi-mcp) describes itself as “MCP server, CLI, and agent skills for XFeedAPI” and documents agent workflows for public X data. |
| **Agent-specific primitive** | [Hosted MCP](https://xfeedapi.com/docs/hosted-mcp) exposes cost previews and explicit per-call budget confirmation. |
| **Autonomy-compatible control plane** | A client can inspect quotas, preview a monitor, create it within an approved budget and pause it later. |
| **M2M integration surface** | REST, MCP, [webhooks and resumable streams](https://xfeedapi.com/docs/x-realtime-monitoring-webhooks) support polling and event-driven consumers. |
| **Identity / delegation** | Usage is attributable to an account key or a paying wallet. Applications supply separate agent identities and approval policies. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `get_account` | Inspect balance, trial access and limits at zero credits. |
| `create_monitor` with `dry_run: true` | Preview a monitoring configuration and cost before activation. |
| `confirm_budget_credits` | Set the maximum authorized cost of a paid tool call. |
| `resync_required` | Obtain a backfill pointer when a stream cursor falls outside the replay window. |

---

## Autonomy Model

1. Discover tools and check the available credits and the operator’s spending policy.
2. Preview an author monitor with `dry_run: true`. Check its cadence and cost against the approved scope.
3. Create the monitor only within that scope. Save its ID and persist the last processed event sequence.
4. Resume using the stored cursor. If replay is unavailable, follow the supplied backfill pointer and deduplicate events before resuming.

---

## Identity and Delegation Model

- A key identifies an XFeedAPI account. Two agents sharing one key share its billing identity.
- Accountless x402 reads settle against the paying wallet. An application can record which agent requested a particular read.
- Keep credentials in the client’s secret store and keep approval decisions in the calling application. The service has no built-in per-agent roles or delegated approval queue.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| REST | Public reads and monitor management. The [migration guide](https://xfeedapi.com/docs/twitterapi-io-migration) covers moving readers from TwitterAPI.io and checking pagination. |
| Hosted MCP | JSON-RPC over Streamable HTTP with tool schemas and credit limits. |
| SSE / WebSocket | Resume with `Last-Event-ID` for SSE or `last_seq` for WebSocket. Replay is bounded. |
| Webhooks | Deliver monitor events to a configured HTTPS receiver. |
| x402 | Per-request USDC quotes on Base Mainnet for eligible REST reads. |

---

## Human-in-the-Loop Support

The operator authorizes the wallet or provisions an API key and defines spending limits. Ask for approval when the requested scope exceeds that policy. A monitor preview provides a concrete cost to review. The caller is responsible for enforcing approval and tracking recurring spend. The X data operations are read-only. Posting, liking, direct messages and private account actions are outside the service’s scope.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing capability |
|---|---|
| A public search page | The agent needs structured results, a pagination cursor and a machine-readable spending limit. |
| A scheduled polling script | The developer would have to implement monitor previews, replay cursors and gap recovery. |

---

## Use Cases

- **Release monitoring** — Watch a project’s public account, recover missed events after reconnecting and link each update to the original post.
- **Research under a fixed budget** — Inspect a search quote, bound the number of pages and preserve source IDs for review.
- **Migration testing** — Compare one page of public results and the continuation cursor before moving a scheduled reader.
