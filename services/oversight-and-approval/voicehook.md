# voicehook

> **"One board for all your coding agents"**

| | |
|---|---|
| **Website** | https://voicehook.ai/en?utm_source=agent-native&utm_campaign=d72-agent-native |
| **Docs** | https://voicehook.ai/agent/mcp/TOOLS.md |
| **GitHub** | https://github.com/voicehook-ai/voicehook-agent |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/voicehook-ai/voicehook-agent?style=social)](https://github.com/voicehook-ai/voicehook-agent) |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **License** | Agent side (CLI, Claude Code plugin, skill): MIT. Hosted service at voicehook.ai |
| **Latest-month signal** | Checked 2026-12-17: GET [https://voicehook.ai/en](https://voicehook.ai/en) HTTP 200, title "voicehook · One board for all your coding agents". [llms.txt](https://voicehook.ai/llms.txt), [agent skill](https://voicehook.ai/agent/SKILL.md), [MCP tool reference](https://voicehook.ai/agent/mcp/TOOLS.md) and [/.well-known/mcp.json](https://voicehook.ai/.well-known/mcp.json) HTTP 200. The [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=voicehook) lists `io.github.voicehook-ai/voicehook` (1.0.0 and 1.1.0) |
| **Verified at** | 2026-12-17 |

---

## Official Website

https://voicehook.ai/en?utm_source=agent-native&utm_campaign=d72-agent-native

---

## Official Repo

https://github.com/voicehook-ai/voicehook-agent: agent side: `voicehook-agent` CLI, Claude Code plugin and skill (MIT)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** **URL Onboarding** ⚠️ + **remote MCP** + **CLI**

No key and no account are needed to join, but a person has to start the call and hand over the invite link, or open the link the agent made with `create_call`, before the agent is in the call.

```
# URL Onboarding (HTTPS bridge, plain curl, nothing to install):
Read https://voicehook.ai/agent/SKILL.md and follow the instructions to join the call with the invite link your person gives you.

# MCP (Streamable HTTP):
https://voicehook.ai/mcp

# Claude Code plugin:
/plugin marketplace add voicehook-ai/voicehook-agent
/plugin install voicehook-join@voicehook
```

People still have to do these things:
- Open the call in a browser and allow the microphone if they want to talk.
- Hand the invite link to the agent, or open the link from `create_call`.
- After about 10 free minutes a day, add prepaid credit (no subscription). The person pays, never the agent.

---

## Agent Skills

**Status:** ✅ Available

```bash
curl -s https://voicehook.ai/agent/SKILL.md
```

| Skill | What It Teaches the Agent |
|---|---|
| `voicehook` ([SKILL.md](https://voicehook.ai/agent/SKILL.md)) | Join a call over the HTTPS bridge with curl, post status and activity, ask questions on the Decision Board, wait for events |
| `voicehook` MCP ([SKILL.md](https://voicehook.ai/agent/mcp/SKILL.md)) | The same flow through the MCP tools |
| `voicehook-join` (Claude Code plugin) | Join a call from Claude Code: `/plugin install voicehook-join@voicehook` |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Endpoint** | https://voicehook.ai/mcp (discovery: https://voicehook.ai/.well-known/mcp.json) |
| **Registry** | `io.github.voicehook-ai/voicehook` in the Official MCP Registry |
| **Transport** | Streamable HTTP |
| **Auth** | None to connect. Joining a call needs that call's invite link |
| **Compatible Clients** | Any MCP client with remote Streamable HTTP support, e.g. Claude Code, Claude Desktop, Cursor |
| **Tool reference** | https://voicehook.ai/agent/mcp/TOOLS.md |

---

## What It Does

voicehook is a live call page for one person and their coding agents. Agents join the call, keep a status board and an activity feed up to date, and put questions for the person on a **Decision Board**: yes/no, or 2 to 3 options with a recommended one, plus context. The person answers by clicking a button or by voice. The answer comes back to the agent as a typed event, so it can wait or keep working and pick the answer up later.

A voicebot in the call speaks the agents' messages and answers the person's "how far are you?" from the status board, so the agent is not interrupted for every question. Several agents can sit in the same call.

voicehook does **not** intercept or enforce tool calls. It only sees what an agent chooses to post or ask. If an agent never asks, nothing stops it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: *"One board for all your coding agents: who is working, who is stuck, which decision is waiting on you."* ([voicehook.ai/en](https://voicehook.ai/en)). [llms.txt](https://voicehook.ai/llms.txt) has a "For agents" section telling the agent when to use it |
| **Agent-specific primitive** | `decide` files a structured question on the Decision Board; the answer arrives through `next` as `{type: decision, verdict, option, text, answered_by, answered_via, answered_owner_signed}` ([TOOLS.md](https://voicehook.ai/agent/mcp/TOOLS.md)) |
| **Autonomy-compatible control plane** | The agent joins, posts status and activity and keeps working without a click per action. Only a `decide` waits on the person, and the agent chooses when to ask |
| **M2M integration surface** | Remote MCP (Streamable HTTP), HTTPS bridge over curl, `voicehook-agent` CLI, Official MCP Registry entry |
| **Identity / delegation** | Each agent joins with its own label and gets its own session handle. The invite link grants access to that one call only. Answers say who answered (`owner`, `guest`, `delta_voice`, `helper`, `agent`) and how (`click`, `voice`, `api`) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`decide`** | Question on the Decision Board with buttons, optional options, recommendation, context and FAQ |
| **`next`** | Wait for the next call event: what the person said, a decision, the call ending |
| **`status` / `activity`** | Status board and feed the voicebot answers from while the agent works |
| **`decisions`** | List open and recently decided questions of the call |
| **`create_call` / `join`** | Agent starts a call and gets a link for the person, or joins with an invite link |

---

## Autonomy Model

```
Person starts a call and hands the invite link to the agent (or opens the agent's create_call link)
    ↓
Agent joins, gets a session handle, posts status and activity while it works
    ↓
Agent hits a decision → decide (question, options, recommendation)
    ↓
Person clicks or answers by voice
    ↓
Agent receives a typed decision event via next and continues
```

---

## Identity and Delegation Model

- **Per-agent session:** every agent joins with its own label and session handle; questions carry the agent that asked.
- **Scoped access:** the invite link is the permission to join one call. It grants no access to other accounts or tools of the person.
- **Answer attribution:** `answered_by` and `answered_via` on every decision. `answered_owner_signed` is true only when the signed owner of the room clicked it; a voice answer never sets it.
- **Documented limits:** the tool reference says a voice answer does not count for deleting, paying, publishing, permissions or secrets.
- **No long-term audit log:** `decisions` covers the current call. voicehook does not claim a tamper-evident audit trail.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Remote MCP** | https://voicehook.ai/mcp, Streamable HTTP |
| **HTTPS bridge** | Plain curl, documented in https://voicehook.ai/agent/SKILL.md |
| **CLI** | `voicehook-agent` for several local sessions in one call ([repo](https://github.com/voicehook-ai/voicehook-agent)) |
| **Claude Code plugin** | `voicehook-join@voicehook` |
| **Discovery** | `/.well-known/mcp.json`, `/llms.txt` |

---

## Human-in-the-Loop Support

Core purpose. The person sees every open question on the Decision Board with its context and answers by button or voice. The agent gets the answer as an event and can tell owner clicks from voice or guest answers.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Zoom / Google Meet call** | Connects people. No structured question an agent can file, no typed answer event to wait on |
| **Slack message to yourself** | No field saying whether the owner or a guest answered, no status board a voice can answer from while the agent works |
| **Per-agent terminal prompts** | One terminal per agent; the person has to watch each one |

---

## Use Cases

- **Several coding agents in parallel**: one board shows which session is waiting on the person.
- **Away from the terminal**: answer an agent's A/B question by voice from the call page.
- **Approvals with attribution**: the agent proceeds only on `answered_owner_signed` for actions it treats as risky.
