# PostRoute

> **"Publish from your AI agent. You decide what goes live."**

| | |
|---|---|
| **Website** | https://postroute.app |
| **Docs** | https://postroute.app/docs |
| **GitHub** | Hosted service. No public server repository is listed in the official documentation. |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **Verified at** | 2026-12-31 |

---

## Official Website

https://postroute.app

---

## Official Repo

The PostRoute team contributed this entry and operates the commercial service. PostRoute hosts the server. The [machine-readable guide](https://postroute.app/llms.txt) documents its tools, scopes and endpoints.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Remote MCP with OAuth 2.1, or REST with a workspace API key.

**Setup from a URL:** ⚠️ An operator creates a workspace, connects the destination accounts and completes OAuth for the MCP client. An agent can read the setup guide on its own. The operator grants access.

For Claude Code, register the remote endpoint:

```bash
claude mcp add -t http postroute https://api.postroute.app/mcp
```

After authorization, call `whoami` to check the workspace, scopes and destinations. To try the review flow before connecting accounts, open the [local sandbox](https://postroute.app/sandbox) and choose **X Thread + Link**. The simulation shows the cost of the root post and its linked reply separately. It makes no platform calls.

---

## Agent Skills

**Status:** ⚠️ The official guide documents the MCP connection. No official standalone skill is listed. To search community packages, run `npx skills find postroute`.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Server** | `https://api.postroute.app/mcp` (hosted) |
| **Transport** | Streamable HTTP |
| **Authentication** | OAuth 2.1 with scoped access |
| **Compatible clients** | Claude Code, Cursor and other clients supporting remote MCP with OAuth |

---

## What It Does

An agent can prepare a post for X, LinkedIn personal accounts or Bluesky, check the exact draft and submit it for review. A reviewer can approve a specific revision. The agent can then look up the publication receipt for that action. If an editor changes the copy while the reviewer is reading it, a check against the older revision fails.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Publish from your AI agent. You decide what goes live.” — [homepage](https://postroute.app) |
| **Agent-specific primitive** | [Preflight and action tools](https://postroute.app/docs) let an agent check a draft, save it and track its revision. |
| **Autonomy-compatible control plane** | The agent can check content, prepare a draft and follow its status within the account's approval policy. The operator chooses which accounts require review. |
| **M2M integration surface** | Remote MCP, REST v1 and publication events are documented in the [protocol guide](https://postroute.app/llms.txt). |
| **Identity / delegation** | A workspace grant scopes access to connected accounts. Drafting and approval use separate permissions. A receipt records how the result was established. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `whoami` | Inspect granted scopes, approval capability and account readiness. |
| `preflight_action` | Check the proposed content and cost before creating an action. |
| `create_action` and `update_action` | Create the action with an idempotency key and edit a pending draft against its current revision. |
| `get_action` and `list_receipts` | Read the outcome and check receipt provenance. |

---

## Autonomy Model

1. Check the workspace grant and select a connected account.
2. Preflight the exact text. If validation fails, revise it and check again.
3. Create one action and keep its ID. On a review-gated account, pause while its state is `pending_approval`.
4. Check the action after review. If the publication outcome is ambiguous, keep the same action open for reconciliation to avoid publishing twice.
5. Record the receipt, distinguishing provider confirmation from manual reconciliation.

---

## Identity and Delegation Model

- An operator connects each social account. Published content uses that account's identity.
- The workspace grant determines which actions the client can take. The default grant omits `actions:approve`.
- The action ID, revision and receipt let the operator trace the post to the draft reviewed. A workspace grant alone provides no proof of a distinct agent identity.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Remote MCP | Streamable HTTP at `https://api.postroute.app/mcp` |
| REST | `POST /api/v1/preflight`, `POST /api/v1/actions` and `GET /api/v1/actions/:id` |
| Webhooks | `action.published`, `action.failed` and `action.ambiguous` |

---

## Human-in-the-Loop Support

On accounts that require approval, a reviewer checks the current draft. Approval uses the expected revision. A stale revision yields HTTP 412, so a client should fetch the current copy and show the change to the reviewer before requesting a fresh decision.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing control |
|---|---|
| A chat message asking “OK to post?” | An editor can change the draft after the reply. The chat message alone cannot enforce the approved revision. |
| A scheduled script that posts and exits | A timeout leaves the caller uncertain whether a post went live. The caller needs a durable action ID and a reconciliation step before trying again. |

---

## Use Cases

- **Release notes** — An agent prepares an announcement. If the release URL changes during review, the editor sees the revised post before approval.
- **Channel-specific copy** — Check a linked X reply and a Bluesky post separately, then attach each destination's receipt to the release record.
