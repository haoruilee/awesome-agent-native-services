# emet-browser

> **Open-source local browser for AI agents (Apache-2.0).**

| | |
|---|---|
| **Website** | https://github.com/kobima6813/emet-browser |
| **Docs** | https://github.com/kobima6813/emet-browser#readme |
| **GitHub** | https://github.com/kobima6813/emet-browser |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |
| **License** | Apache-2.0 |
| **Disclosure** | Submitted by the author of emet-browser |

---

## Official Website

https://github.com/kobima6813/emet-browser

---

## Official Repo

https://github.com/kobima6813/emet-browser

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local CLI or stdio MCP

⚠️ **Local setup required.** The agent uses a local CLI or stdio MCP after setup, and there is no hosted URL to join.

**The quickest path for an agent to start using this service.**

```
# MCP:
npx emet-browser setup claude   # previews the MCP config; add --write to install
```

Also supports `codex`, `cursor` and `windsurf`. Permanent install: `npm install -g emet-browser`, then `emet setup claude --write`.

---

## Agent Skills

**Status:** ✅ Available as a file; no separate install command documented

| Skill | What It Teaches the Agent |
|---|---|
| [`emet-browser`](https://github.com/kobima6813/emet-browser/blob/main/SKILL.md) | Browse websites, read compact page maps, extract visible data and verify browser actions |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/kobima6813/emet-browser |
| **Transport** | stdio (`emet mcp`) |
| **Auth** | No account needed for local browsing and verification |
| **Compatible Clients** | Claude Code, Claude Desktop, Codex, Cursor, Windsurf, and other MCP clients |

---

## What It Does

emet-browser is an open-source local browser for AI agents, licensed under Apache-2.0. It provides page maps with refs, structured actions and a verdict for each step. Source: https://github.com/kobima6813/emet-browser

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Quote: "Browse websites, read compact page maps, extract visible data and verify browser actions using the local emet CLI or MCP server." Source: https://github.com/kobima6813/emet-browser/blob/main/SKILL.md |
| **Agent-specific primitive** | Agent browser sessions with page maps and reference-based actions, plus a verdict for each action. Quote: "Each step comes back with a verdict like `ok`, `no_effect`, `page_reported_error` or `request_failed`." Source: https://github.com/kobima6813/emet-browser#why-developers-switch |
| **Autonomy-compatible control plane** | Local zero-key stdio MCP server. After setup, the agent can open pages and perform actions without a human clicking through each step. If an outcome is uncertain, the README says to look for a receipt before retrying a write. Source: https://github.com/kobima6813/emet-browser#readme |
| **M2M integration surface** | Local stdio MCP server (`emet mcp`), CLI, JSON-lines session server (`emet serve`), and Node.js API. Source: https://github.com/kobima6813/emet-browser#readme |
| **Identity / delegation** | Quote: "Each MCP process owns one session." Source: https://github.com/kobima6813/emet-browser#readme. Local browsing and verification need no account. The README documents single sessions per MCP process and does not document dedicated per-agent identities or delegated credentials. Verification uses browser-observed signals and does not always establish the outcome. Quote: "If the outcome is uncertain, look for a receipt before retrying a write." Source: https://github.com/kobima6813/emet-browser#readme |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Browser session** | Each MCP process owns one session |
| **Page map and references** | `open` and `observe` return a page map; `click`, `fill`, `select` and `press` use the latest reference |
| **Action verdict** | Each step returns a verdict such as `ok`, `no_effect`, `page_reported_error` or `request_failed` |
| **Save verification** | Checks what a fresh visit shows after a save when it can do so safely |
| **Diff** | Shows which controls and text an action changed |
| **Workflow replay** | Saves a successful run and replays it later |

---

## Autonomy Model

1. The user registers the local server with their MCP client.
2. The agent opens a page with `open` and gets a page map.
3. The agent acts on a reference from the latest page map.
4. emet-browser returns the result and verification status.
5. The agent reads the result and decides what to do next. If the outcome is uncertain, it should look for a receipt before retrying a write.
6. The agent closes the browser with `close`.

---

## Identity and Delegation Model

- Each MCP process owns one session.
- Local browsing and verification need no account.
- Sessions retain cookies across steps.
- The README does not document dedicated per-agent identities or delegated credentials.
- The light engine shares the Node process with your application. For unfamiliar pages, the README recommends Chromium and an isolated environment.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Local stdio server, `emet mcp` |
| CLI | `emet` commands, including `emet open` and `emet run` |
| JSON-lines session server | `emet serve` |
| Node.js API | Library interface documented in the README |

---

## Human-in-the-Loop Support

The user installs and connects the server. The README does not describe a dedicated human takeover or approval interface for local browsing. An uncertain result tells the agent to look for a receipt before retrying a write.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Human web browser** | Designed for a person to read and operate a visual page, without a built-in structured action verdict for an agent |

---

## Use Cases

- **Filling forms** - an agent fills and submits a form and checks whether the change was saved.
- **Collecting visible data** - an agent opens pages and extracts visible data for a recurring task.
- **Repeating browser work** - an agent saves a successful workflow and replays it.
