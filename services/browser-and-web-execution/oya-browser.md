# Oya Browser

> **"Oya completes one payer portal case. You keep the steps as code."**

| | |
|---|---|
| **Website** | https://oyabrowser.com/ |
| **Docs** | https://oyabrowser.com/docs |
| **GitHub** | https://github.com/oya-browser/oya-browser |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution](README.md) |
| **License** | Sustainable Use License for the browser platform, MIT for the SDKs and CLI |
| **Verified at** | 2026-12-15 |
| **URL onboarding** | ⚠️ Requires human setup. See onboarding below. |
| **Disclosure** | [Proposed by a project maintainer](https://github.com/haoruilee/awesome-agent-native-services/issues/416). |

## Official Website

https://oyabrowser.com/

## Official Repo

https://github.com/oya-browser/oya-browser

Checked 2026-12-15: this repository returns HTTP 200, and oyabrowser.com links to it. The previous GitHub organization name OyadotAI returns HTTP 404.

## How to Use (Agent Onboarding)

**Interaction pattern:** Desktop or cloud MCP

On desktop, install Oya Browser, finish the welcome screen, and click **Connect** for the coding client. Restart the client session and ask it to open a page and report its title. For cloud use, an owner can claim the agent-created key and supply it to the client. ⚠️ Both routes require a person to complete setup. See the [connection guide](https://github.com/oya-browser/oya-browser#install-for-claude-code-or-codex).

## Agent Skills

**Status:** ✅ Available. The [Claude Code browser skill](https://github.com/oya-browser/oya-browser/tree/main/plugins/oya-browser/skills/oya-browser) ships with the Oya Cloud plugin. In Claude Code, run `/plugin marketplace add oya-browser/oya-browser`, then `/plugin install oya-browser@oya`. The skill guides browsing with the connected tools. Desktop users connect from the app.

## MCP

**Status:** ✅ Available. The desktop app exposes local HTTP MCP after the person connects a client. Cloud clients such as Codex can connect over HTTP with `codex mcp add oya-cloud --url https://oyabrowser.com/mcp/pool --bearer-token-env-var OYA_API_KEY`. The cloud endpoint accepts MCP initialization before authentication, but pool operations require authorization. See the [official setup](https://github.com/oya-browser/oya-browser).

## What It Does

An agent reserves a browser session, navigates and interacts with pages, and can record its work as a playbook for later replay with different inputs. A person can take control of the same running session and return it to the agent.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| Agent-first positioning | The [README](https://github.com/oya-browser/oya-browser) describes “an agentic browser your agents run in the cloud or self-hosted.” |
| Agent-specific primitives | Session reservations, recorded playbooks, and takeover leases preserve the relationship between an agent and its browser state. |
| Autonomy-compatible control | The agent performs permitted steps independently. Project policy can restrict hosts or require a person for designated hosts. |
| Machine interface | HTTP MCP and the TypeScript and Python SDKs expose browser operations to agent clients. |
| Identity and delegation | The [control-plane documentation](https://github.com/oya-browser/oya-browser/blob/main/docs/control-plane.md) describes credential roles, single-use session-bound connection tickets, and caller-bound takeover leases. |

## Primary Primitives

| Primitive | Operational role |
|---|---|
| Browser session | Reserves a browser the caller can act in and later release. |
| Playbook | Records a workflow for replay with new inputs. |
| Takeover lease | Grants temporary control of an existing session to a person. |

## Autonomy Model

1. An authorized client reserves a session and receives connection details.
2. The agent performs browser actions within project policy and can save the workflow as a playbook.
3. A later run replays matching steps without a model call. A person can take over when needed.

## Identity and Delegation Model

- Project credentials carry roles. Agents sharing one key share its identity for attribution.
- A connection ticket is single-use and scoped to the browser session.
- Audit events can be inspected by session. A takeover lease is bound to the caller’s credential.

## Protocol Surface

| Interface | Purpose |
|---|---|
| Local or cloud HTTP MCP | Gives compatible agent clients browser tools. |
| TypeScript and Python SDKs, CLI | Manage sessions and run workflows. The [SDK example](https://github.com/oya-browser/oya-browser/blob/main/examples/sdk/05-playbooks.ts) records and replays a task. |

## Human-in-the-Loop Support

A person can watch an active session and take control under a time-limited lease. This lets the person complete an interactive step in the same browser context before the agent resumes.

## Why Generic Alternatives Do Not Qualify

| Alternative | Difference |
|---|---|
| Raw browser debugging connection | Provides page control. The application must supply reservation, scoped connection tickets, handover, and audit records itself. |

## Use Cases

- Record a portal workflow and replay it with different case inputs.
- Hand an interactive step to a person while preserving the agent's current browser session.
