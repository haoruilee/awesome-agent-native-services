# ScrutifAI

> **"Give your AI a team and computers"**

| | |
|---|---|
| **Website** | https://scrutifai.com |
| **Docs** | https://github.com/scrutifai/scrutifai/blob/main/docs/connect.md |
| **GitHub** | https://github.com/scrutifai/scrutifai |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | AGPL-3.0 |
| **Disclosure** | The contributor is a ScrutifAI founder with a financial interest in the service. |
| **Latest-month signal** | The [maintainer's live check](https://github.com/haoruilee/awesome-agent-native-services/issues/641#issuecomment-8207496691) found the homepage and repository online and received HTTP 401 on an unauthenticated MCP request. |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://scrutifai.com

## Official Repo

https://github.com/scrutifai/scrutifai

The repository contains the MCP server, client integrations and the Windows app for running desktops locally with Docker Desktop. ScrutifAI also offers hosted computers.

## How to Use (Agent Onboarding)

**Interaction pattern:** Hosted MCP with account authorization

⚠️ The URL alone cannot enroll an agent. Sign in with OAuth or supply a token from the account's Connect page.

For Claude Code, register the hosted connector with this command.

```bash
claude mcp add --transport http --scope user scrutifai https://app.scrutifai.com/mcp
```

Open `/mcp`, select ScrutifAI and sign in. Ask the agent to call `start_computer` and share the returned `watch_url`. The [connection guide](https://github.com/scrutifai/scrutifai/blob/main/docs/connect.md) covers other clients and local installations.

## Agent Skills

**Status:** ✅ Available

From a checkout of the [official repository](https://github.com/scrutifai/scrutifai), run these commands in Claude Code.

```text
/plugin marketplace add ./integrations/claude-code-plugin
/plugin install scrutifai@scrutifai
```

| Skill | Purpose |
|---|---|
| [scrutifai-computers](https://github.com/scrutifai/scrutifai/blob/main/integrations/claude-code-plugin/skills/scrutifai-computers/SKILL.md) | Start a desktop, work with files and return the outputs. |
| [scrutifai-team](https://github.com/scrutifai/scrutifai/blob/main/integrations/claude-code-plugin/skills/scrutifai-team/SKILL.md) | Propose workers, coordinate their tasks and review their work. |

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | [ScrutifAI server implementation](https://github.com/scrutifai/scrutifai/blob/main/api/routes/mcp.py) |
| **Endpoint** | `https://app.scrutifai.com/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth or a bearer token from Connect |
| **Compatible Clients** | Claude Code, Codex, Cursor, VS Code and other HTTP MCP clients |

## What It Does

ScrutifAI gives an agent a Linux desktop with a browser, LibreOffice and Python. The agent can use the screen and shell in the same session. For a team task, a lead can divide the work among agents on separate desktops, exchange files and review the result. A person can watch the screens live and replay the recordings afterward.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Give your AI agents their own computers, and watch them work as a team.” — [official README](https://github.com/scrutifai/scrutifai) |
| **Agent-specific primitive** | [`start_computer`](https://github.com/scrutifai/scrutifai/blob/main/integrations/codex/scrutifai/SKILL.md) returns a `run_id` for the agent and a `watch_url` for the person following its work. |
| **Autonomy-compatible control plane** | The [desktop tools](https://github.com/scrutifai/scrutifai/blob/main/docs/claude-code-connector.md) let the agent inspect an app, act, verify the result and collect files in one run. |
| **M2M integration surface** | The [MCP connector](https://github.com/scrutifai/scrutifai/blob/main/docs/connect.md) and [REST API](https://github.com/scrutifai/scrutifai/blob/main/docs/api.md) expose computer and team operations. |
| **Identity / delegation** | [Revocable account tokens](https://github.com/scrutifai/scrutifai/blob/main/SECURITY.md) authorize computer and team operations. The run ID identifies a session. It does not grant a worker separate credentials. |

## Primary Primitives

| Primitive | Purpose |
|---|---|
| `start_computer` | Start a Linux desktop with selected input files. |
| `run_id` | Direct successive actions to the same desktop. |
| `watch_url` | Open a live view of the run. |
| `propose_workers` | Submit a proposed division of labor to the team page. |
| `stop_computer` | End the session and return download links for files saved in `/home/agent/output`. |

## Autonomy Model

1. The agent starts a computer and shares the watch link.
2. It uses the run ID to inspect the screen, control apps or run commands.
3. It checks the result and saves deliverables in `/home/agent/output`.
4. When the work is complete, it stops the computer and returns the file links.

## Identity and Delegation Model

- A Connect token can control the account's computers and teams. The account holder can revoke it on the Connect page.
- A `run_id` ties actions to a desktop session. Workers have separate desktops without separate account credentials.
- [MCP and REST share a limit of 120 calls per minute per token](https://github.com/scrutifai/scrutifai/blob/main/docs/api.md).

## Protocol Surface

| Interface | Operations |
|---|---|
| MCP | Start and stop computers, control the desktop, propose workers and send messages. |
| REST | Create a run with `POST /v1/computers`, then use its ID for commands, screenshots, files and shutdown. |
| SDKs | Python and TypeScript clients for the REST API. |

## Human-in-the-Loop Support

In the [team skill](https://github.com/scrutifai/scrutifai/blob/main/integrations/claude-code-plugin/skills/scrutifai-team/SKILL.md), the lead proposes workers and normally waits for the user to press **Start workers**. If the user enables auto-start, a proposal that fits their settings can launch immediately. The user can watch each desktop, message an agent during a run and review recordings afterward.

## Why Generic Alternatives Do Not Qualify

| Alternative | What the developer would have to add |
|---|---|
| A Docker container | Desktop controls for the agent, a live view for the user and a way to return the run's files. |
| A remote desktop client | An agent interface for requesting workers, approving a team plan and collecting outputs across sessions. |

## Use Cases

- Clean a spreadsheet with Python, check its formatting in LibreOffice and return the workbook.
- Give a developer and a tester separate desktops so they can reproduce a bug and verify a fix.
- Split research across workers, then have the lead check the sources and assemble a report.
