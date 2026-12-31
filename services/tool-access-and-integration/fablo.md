# Fablo

> **"Your whole ad team, in one chat."**

| | |
|---|---|
| **Website** | https://fabloads.com/ |
| **Docs** | https://fabloads.com/developers.md |
| **GitHub** | https://github.com/Fablo-Ads/fablo-marketplace |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **URL onboarding** | ⚠️ A person must sign in with a Fablo account and authorize the client. |
| **Disclosure** | Submitted by a member of the Fablo team with a commercial interest in the service. |
| **Latest-month signal** | https://fabloads.com/llms.txt and https://fabloads.com/developers.md returned HTTP 200. An unauthenticated MCP `initialize` at https://fabloads.com/mcp returned HTTP 401 with OAuth protected-resource metadata. No paid generation was tested. |
| **Verified at** | 2026-12-31 |

---

## Official Website

https://fabloads.com/

This entry covers the hosted MCP workflow for delegating ad production, not the browser chat on its own.

---

## Official Repo

https://github.com/Fablo-Ads/fablo-marketplace

The MIT license covers the plugin and skills. The hosted service is proprietary.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Remote MCP with OAuth (⚠️ a person signs in to Fablo).

```sh
claude mcp add --transport http --scope user fabloads https://fabloads.com/mcp
```

In Claude Code, open `/mcp`, select `fabloads` and choose Authenticate. ⚠️ A person signs in to Fablo and grants access. See [setup for other clients](https://fabloads.com/how-to-connect/).

Test the connection with `get_credits`. It reads the balance for free. Do not use `send_message` as a connectivity test: it can start paid work immediately.

---

## Agent Skills

**Status:** ✅ Available. The plugin includes the connector and ten skills.

To use the [skill bundle](https://github.com/Fablo-Ads/fablo-marketplace/tree/main/plugins/fablo/skills) instead of the standalone connector in Claude Code:

```sh
claude plugin marketplace add Fablo-Ads/fablo-marketplace
claude plugin install fablo@fablo-marketplace
```

| Skill | What It Teaches the Agent |
|---|---|
| `fablo-setup` | Connect the account and choose a brand. |
| `fablo-product-video` | Turn product photos or footage into a video ad. |
| `fablo-static-ads` | Request a set of image ads. |
| `fablo-ugc-ad` | Brief a creator-style video with an AI presenter. |
| `fablo-ai-presenter` | Request a presenter-led explainer. |
| `fablo-animated-ad` | Specify an animation style. |
| `fablo-vsl` | Brief a long-form video sales letter. |
| `fablo-hook-variations` | Ask for alternate openings to an existing ad. |
| `fablo-competitor-ad-remake` | Use a reference ad's structure for a different product. |
| `fablo-edit-ad` | Revise an ad in its original chat. |

---

## MCP

**Status:** ✅ Available.

| Detail | Value |
|---|---|
| **Endpoint** | `https://fabloads.com/mcp` ([server card](https://fabloads.com/.well-known/mcp/server-card.json)) |
| **MCP Repo** | [Client plugin](https://github.com/Fablo-Ads/fablo-marketplace); server source is not public. |
| **Transport** | Streamable HTTP |
| **Authentication** | [OAuth 2.1](https://fabloads.com/auth.md) with PKCE and dynamic client registration |
| **Compatible Clients** | Claude Code, Codex, Cursor and other clients that support remote MCP with OAuth |

---

## What It Does

An assistant can give Fablo's agent a product page and a brief, follow the production steps and return a finished MP4 or image. If the user wants a different opening, the assistant can request that change in the same chat. The MCP tools do not publish ads to social networks.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Connect Fablo (remote MCP at https://fabloads.com/mcp) and they can hand an ad request to Fablo's agent, follow it, and give you a download link to the finished MP4 or image.” — [Agent guide](https://fabloads.com/llms.txt) |
| **Agent-specific primitive** | The client keeps a `chatId` and a `cursor` so it can resume the handoff, collect new questions and files, and request revisions. |
| **Autonomy-compatible control plane** | Once connected, the client can check credits, submit an authorized brief and retrieve results without a browser click per step. There is no separate quote approval gate. |
| **M2M integration surface** | [MCP and REST](https://fabloads.com/developers.md) expose the same ten operations. |
| **Identity / delegation** | [OAuth](https://fabloads.com/auth.md) delegates access to the user's account, not a separate agent identity. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `chatId` | Connects a brief, clarification, delivery and later edits. |
| `cursor` | Lets `get_chat_updates` return only new replies, steps and files. |
| `requestId` | Retrying the same message with identical fields and ID within 24 hours returns the same turn without charging twice. |
| `fileKey` | Identifies an uploaded asset or finished creative independently of its temporary download URL. |

---

## Autonomy Model

1. Check `get_credits`. Optionally select a brand and template or upload the user's assets.
2. Call `send_message` with the authorized request in the user's own words and a fresh `requestId`. Save the returned `chatId` and `cursor`.
3. While the status is `working`, call `get_chat_updates` with the latest cursor. If Fablo asks a question, relay it to the user and send their answer in the same chat with a new request ID.
4. Check the status and notices. For a finished file, pass its `fileKey` to `get_download_link`. Anyone with the link can use it for 30 minutes, so share it only with the intended recipient.
5. For a revision, send the user's feedback with the same `chatId` and a new `requestId`.

---

## Identity and Delegation Model

- The connected client uses the user's Fablo account and credit balance. REST also accepts an account API key.
- Chat and request IDs identify work, not who authorized it. They do not provide a per-agent wallet or an independent approval log.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Streamable HTTP at `https://fabloads.com/mcp` |
| REST | [OpenAPI 3.1](https://fabloads.com/api/v1/openapi.json) for server-side clients |
| Discovery | [Agent guide](https://fabloads.com/llms.txt) and [server card](https://fabloads.com/.well-known/mcp/server-card.json) |

---

## Human-in-the-Loop Support

The user signs in and may need to answer creative questions. Only `send_message` can start paid work. Fablo reports the expected and maximum cost in its first reply, not as a separate approval step. `stop_chat` stops the turn and refunds jobs that have not started. Running jobs finish and remain charged. See [costs and cancellation](https://fabloads.com/developers.md) and [pricing](https://fabloads.com/pricing.md).

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| Browser-only ad editor | A person can export a video, but an agent cannot resume the brief or retrieve new files through a tool call. |
| Single-shot clip endpoint | Returning a clip does not give the caller an ongoing conversation for questions and edits to that ad. |

---

## Use Cases

- Produce a vertical product ad from a product page and supplied photos.
- Request three different openings for the same video.
- Return a finished image ad, then revise its offer in the original chat.
