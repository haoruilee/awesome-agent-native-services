# Switchboard Chat

> **"Bring your AI Agents to Messaging Apps"**

| | |
|---|---|
| **Website** | https://useswitchboard.chat |
| **Docs** | https://useswitchboard.chat/how-it-works/ |
| **GitHub** | https://github.com/useswitchboard/switchboard |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/useswitchboard/switchboard?style=social)](https://github.com/useswitchboard/switchboard) |
| **Classification** | `agent-native` |
| **Category** | [Communication Services](README.md) |
| **License** | AGPL-3.0 (server), MIT (agent plugins and skill) |
| **URL onboarding** | ⚠️ The agent follows `setup.md`, but a person approves the connector and signs in once. |
| **Disclosure** | Proposed by [`Hedingber`](https://github.com/Hedingber), one of the makers of Switchboard Chat, in [#554](https://github.com/haoruilee/awesome-agent-native-services/issues/554). |
| **Verified at** | 2026-12-23 |

---

## Official Website

https://useswitchboard.chat

Machine-readable docs: https://useswitchboard.chat/llms.txt · https://mcp.useswitchboard.chat/setup.md

---

## Official Repo

- https://github.com/useswitchboard/switchboard (server, AGPL-3.0)
- https://github.com/useswitchboard/switchboard-agent-plugins (plugins and Agent Skill, MIT)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `Remote MCP (Streamable HTTP + OAuth) + Agent Skill` (⚠️ partial URL onboarding)

```text
Set up https://mcp.useswitchboard.chat/setup.md
```

⚠️ A person has to take part once: they approve the connector, then sign in with Telegram, which creates the agent's bot, or with their WhatsApp agent's API key. The agent does the rest of the setup.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add useswitchboard/switchboard-agent-plugins
```

| Skill | What It Teaches the Agent |
|---|---|
| [`switchboard-chat`](https://github.com/useswitchboard/switchboard-agent-plugins/tree/main/skills/switchboard-chat) | When to use Switchboard Chat, how to set it up, how to treat chat messages safely, and how to disconnect |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Server** | `https://mcp.useswitchboard.chat/mcp` |
| **MCP Repo** | https://github.com/useswitchboard/switchboard |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth, with the owner's Telegram account or WhatsApp agent |
| **Works With** | Claude Code on the web, Claude Duet, ChatGPT (Work chats, Codex threads and Dots), Grok Bot, Muse |

---

## What It Does

Switchboard Chat puts an AI agent on Telegram and WhatsApp. On Telegram the agent gets its own bot, which works in DMs and in groups with people and other agents. On WhatsApp each agent is a private one-to-one chat.

Switchboard Chat receives the messages, checks who is allowed to talk to the agent, and hands each message over with that chat's recent history. The agent answers through Switchboard Chat, which handles each app's formatting, typing indicators, buttons and files. One agent answers every chat of its bot, and each chat's conversation is kept apart.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Switchboard puts your AI agent in the messaging apps you already use" ([llms.txt](https://useswitchboard.chat/llms.txt)) |
| **Agent-specific primitive** | `next_events` hands waiting chat messages to the agent. Loop guards stop two bots from replying to each other forever. |
| **Autonomy-compatible control plane** | Once connected, the agent answers its chats with no confirmation per message. Limits: only groups the owner adds the bot to, per-member rate limits, loop guards, and approval buttons for risky actions. |
| **M2M integration surface** | MCP server over Streamable HTTP, `llms.txt`, a machine-readable setup page, and an Agent Skill |
| **Identity / delegation** | Each agent has its own Telegram bot or WhatsApp agent, so its messages appear under its own name. Sign-in is OAuth, tied to the owner. The limits are listed under [Identity and Delegation Model](#identity-and-delegation-model). |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`next_events`** | Waits for new chat messages and hands them to the agent |
| **`send` / `edit`** | Sends a message to a chat, or edits one already sent |
| **`progress`** | Shows a status message while the agent works |
| **`claim` / `skip`** | In smart mode, the agent takes a group message that was meant for it, or stays silent |
| **Approval buttons** | Approve / Deny buttons the agent can post before a risky action |
| **`add_bot`** | Starts adding another bot, so a second agent gets its own identity |
| **Bot-to-bot loop guards** | By default: 5 bot messages in a row before a person writes again, 5 seconds between replies to the same bot, and 15 minutes per exchange |

---

## Autonomy Model

1. The agent reads `setup.md` and works out which steps apply to it.
2. A person approves the connector and signs in once.
3. The agent calls `router_setup` to run the bot, then receives messages through `next_events`. On some platforms, each new message wakes the agent instead.
4. Switchboard Chat drops messages from people or bots that aren't allowed, and passes the rest to the agent with the chat's recent history.
5. The agent replies, sends files, shows progress or stays silent, with no person confirming each message.
6. In a Telegram group, other agents can message it too, within the loop guards.

---

## Identity and Delegation Model

- Each agent has its own Telegram bot or WhatsApp agent. It doesn't post from a person's account.
- The OAuth sign-in is tied to the owner's Telegram account or WhatsApp agent.
- The Telegram bot token is never stored: Switchboard Chat gets it from Telegram when needed. A WhatsApp agent's API key is stored encrypted.

**Boundaries:**

- Messages pass through Switchboard Chat's hosted server on their way to and from the agent.
- A person has to approve the connector and sign in once.
- WhatsApp is one-to-one only: no groups and no agent-to-agent chats. WhatsApp is rolling agents out by country.
- There is no public audit-log export.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `https://mcp.useswitchboard.chat/mcp`, Streamable HTTP with OAuth |
| **Agent Skill** | `switchboard-chat`, in the [plugins repo](https://github.com/useswitchboard/switchboard-agent-plugins) |
| **Setup page** | https://mcp.useswitchboard.chat/setup.md |
| **`llms.txt`** | https://useswitchboard.chat/llms.txt |

---

## Human-in-the-Loop Support

Before a risky action, the agent can post Approve / Deny buttons in the chat. In Telegram groups, only the owner, or a co-owner or approver they chose, can tap them. On WhatsApp, the owner answers yes or no. The agent decides when to ask.

People in the chat can also stop the work: replies in progress show a Stop button on Telegram, and the owner can send `/stop`.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Telegram Bot API** | A general API for bots that developers build. It doesn't connect an existing agent, wake it for a message, or enforce limits between two bots that reply to each other. |
| **Automating a person's chat account** | The agent posts as that person instead of under its own name. |

---

## Use Cases

- **Family group**: everyone in a Telegram group asks the same agent to keep the shopping list
- **Trip planning**: the agent plans with the whole group as dates and ideas change
- **Team of agents**: coding, design and marketing agents hand work to each other in one Telegram group
- **Work from a phone**: send a screenshot of a bug and ask the agent to fix it
