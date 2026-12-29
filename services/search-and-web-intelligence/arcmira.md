# Arcmira

> **"YouTube transcript search and monitoring for your AI."**

| | |
|---|---|
| **Website** | https://arcmira.com/mcp |
| **Docs** | https://arcmira.com/docs/mcp-server |
| **GitHub** | https://github.com/arcmira/mcp |
| **Classification** | `agent-native` |
| **Category** | [Search & Web Intelligence Services](README.md) |
| **License** | Hosted service with public MCP client documentation |
| **Verified at** | 2026-12-26 |
| **Latest-month signal** | Checked 2026-12-28: `https://arcmira.com/mcp`, `https://arcmira.com/docs/mcp-server`, and `https://github.com/arcmira/mcp` responded with status 200. The hosted Streamable HTTP MCP endpoint is `mcp.arcmira.com/mcp`; an unauthenticated GET responded with status 401 with its OAuth resource metadata, as expected for a protected machine endpoint. |

---

## Official Website

https://arcmira.com/mcp

The overview page describes Arcmira as transcript search and monitoring for AI, with exact quotes, full transcripts, speakers, clips, mentions, sponsors, and alerts.

---

## Official Repo

https://github.com/arcmira/mcp

The public MCP repository contains the server documentation, client setup examples, and protocol-facing reference material.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Hosted Streamable HTTP MCP with OAuth or bearer credentials.

**Quickest verified path:** Add `mcp.arcmira.com/mcp` as a Streamable HTTP MCP server, then complete the host's sign-in flow when prompted.

The overview and reference pages are available at https://arcmira.com/mcp and https://arcmira.com/docs/mcp-server.

---

## Agent Skills

**Status:** ⚠️ Not yet published as a standalone Agent Skill

Search community skills for Arcmira if a client requires a skill package. The hosted MCP server is the primary machine interface.

---

## MCP

**Status:** ✅ Available hosted Streamable HTTP MCP

| Detail | Value |
|---|---|
| **Endpoint** | `mcp.arcmira.com/mcp` |
| **Transport** | Streamable HTTP |
| **Authentication** | OAuth or bearer account key |
| **Tools** | `arcmira_describe`, `arcmira_execute_read`, `arcmira_execute_write`, `arcmira_feedback`, `arcmira_youtube_transcript`, and `arcmira_momentum` |
| **Compatible Clients** | Claude, ChatGPT, Cursor, Codex, Grok, and other Streamable HTTP MCP clients |
| **Repository** | https://github.com/arcmira/mcp |

---

## What It Does

Arcmira gives AI agents structured access to YouTube and podcast transcripts. An agent can search for exact phrases, read a video transcript in timestamped windows, identify speakers when known, retrieve clips and mentions, inspect sponsors and ad reads, and monitor people, brands, companies, or phrases for new appearances.

The read surface returns bounded JSON with transcript lines, timestamps, links, entities, and source notes. The write surface creates or updates monitors and starts paid transcription or translation for an unindexed video when the account plan and on-demand budget allow it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | The MCP server describes Arcmira as YouTube transcript search and monitoring for AI. - https://arcmira.com/docs/mcp-server |
| **Agent-specific primitive** | Timestamped transcript windows, exact quote search, speaker attribution, entity resolution, sponsor detection, and monitor alerts are returned as machine-readable fields. |
| **Autonomy-compatible control plane** | After OAuth or bearer setup, an agent can run read programs and monitor operations without a per-call browser confirmation. Plan credits and the on-demand budget gate metered reads. |
| **M2M integration surface** | Hosted Streamable HTTP MCP at `mcp.arcmira.com/mcp`, public reference docs, and JSON results from the Arcmira client methods. |
| **Identity / delegation** | Account-scoped OAuth or bearer credentials authorize the agent. Arcmira records request and call identifiers, while monitor notifications use the account's configured email, Slack, or webhook destination. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Transcript windows** | Read one YouTube video by URL or ID with timestamped lines, speaker fields when known, and `next_start` pagination. |
| **Exact quote search** | Search indexed transcripts for a phrase and return matching passages with timestamped watch links. |
| **Entity resolution** | Resolve a person, organization, product, channel, or topic before using an ID filter. |
| **Mention monitoring** | Create monitors, attach entities or names, and receive alerts when new YouTube mentions arrive. |
| **Sponsor and ad-read lookup** | Find sponsorship segments and commercial mentions in indexed episodes. |
| **Momentum** | Compare entity mention volume over a selected window with top shows and signal fields. |

---

## Autonomy Model

1. The agent adds the hosted MCP endpoint and completes OAuth or receives a bearer key.
2. The agent calls `arcmira_describe` to load the relevant method and error contract.
3. For one video, it calls `arcmira_youtube_transcript` with a YouTube URL and follows `next_start` for longer windows.
4. For a phrase or entity, it resolves the name and runs an `arcmira_execute_read` program against search, mentions, sponsors, or momentum.
5. For ongoing coverage, it uses `arcmira_execute_write` to create a monitor and configure alert delivery.
6. If a result is missing or wrong, it can send the returned call identifier to `arcmira_feedback`.

---

## Identity and Delegation Model

- OAuth or bearer credentials are scoped to an Arcmira account and its plan.
- Reads use the account's credits, then its configured on-demand budget. The agent does not submit a spending amount to a tool.
- Monitor alerts are delivered to the account's configured email, Slack, or webhook destination.
- Request and call identifiers make tool activity traceable without claiming a separate delegated identity for every agent.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Hosted MCP | Streamable HTTP at `mcp.arcmira.com/mcp` |
| MCP tools | `arcmira_describe`, `arcmira_execute_read`, `arcmira_execute_write`, `arcmira_feedback`, `arcmira_youtube_transcript`, `arcmira_momentum` |
| Documentation | https://arcmira.com/docs/mcp-server |
| Overview | https://arcmira.com/mcp |
| Authentication | OAuth or bearer account key |

---

## Human-in-the-Loop Support

The normal read and monitor loop is machine-operated after account authorization. A person may complete the one-time OAuth sign-in, change plan or budget settings, or review alert destinations. Protected reads return a structured error with an unlock URL when a plan or budget gate blocks the request.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **YouTube web search** | Human-oriented pages do not provide bounded transcript windows, exact quote timestamps, speaker fields, or monitor operations. |
| **Raw caption downloads** | Caption tracks omit Arcmira's entity resolution, sponsor and ad-read fields, monitor alerts, and account-aware quality and budget behavior. |
| **Generic web search APIs** | Search results do not expose a transcript-specific schema for quote retrieval, timestamped clips, speakers, mentions, and episode monitoring. |

---

## Use Cases

- **Quote verification** - find the exact second a person or brand was mentioned and return a watch link.
- **Podcast research** - read long episodes in bounded windows and retain speaker and timestamp context.
- **Entity monitoring** - alert a research workflow when a tracked name appears in a newly indexed episode.
- **Sponsor analysis** - identify ad reads and sponsorship mentions across shows.
- **Trend review** - compare recent mention momentum across channels and time windows.
