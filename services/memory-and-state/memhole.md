# memhole

> **"Every Claude Code chat, searchable."**

| | |
|---|---|
| **Website** | https://memhole.dev/ |
| **Docs** | https://github.com/nanafy/memhole/blob/master/README.md |
| **GitHub** | https://github.com/nanafy/memhole |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/nanafy/memhole?style=social)](https://github.com/nanafy/memhole) |
| **Classification** | `agent-native` |
| **Category** | [Memory & State Services](README.md) |
| **License** | Apache-2.0 |
| **URL onboarding** | ⚠️ Install locally with `npm i -g memhole` or through the plugin marketplace. |
| **Latest-month signal** | Checked 2026-12-24. The [homepage](https://memhole.dev/), [repository](https://github.com/nanafy/memhole) and [npm registry entry](https://registry.npmjs.org/memhole/latest) returned HTTP 200. |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://memhole.dev/

---

## Official Repo

https://github.com/nanafy/memhole

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local MCP server over stdio

With Node.js 22 or newer, install the CLI and start the server.

```bash
npm i -g memhole
memhole mcp
```

On Linux x64, use `ONNXRUNTIME_NODE_INSTALL=skip npm i -g memhole` for the install step. For ongoing use, let the client launch the process with this MCP configuration.

```json
{
  "mcpServers": {
    "memhole": { "command": "memhole", "args": ["mcp"] }
  }
}
```

The first start downloads local models and indexes existing chats. In a new session, ask the agent to find the last failing test and show the original message with the rerun command.

---

## Agent Skills

**Status:** ✅ Available through the plugin marketplace

```bash
codex plugin marketplace add nanafy/memhole
codex plugin add memhole@nanafy
```

Open `/hooks` in Codex and trust the plugin's hooks to keep indexing after replies. See the [setup instructions](https://github.com/nanafy/memhole#set-it-up) for other clients.

| Skill | What It Teaches the Agent |
|---|---|
| [`checkpoint`](https://github.com/nanafy/memhole/blob/master/codex/plugin/skills/checkpoint/SKILL.md) | Compare the previous session with the current branch and working tree before resuming work. |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/nanafy/memhole |
| **Transport** | stdio via `memhole mcp` |
| **Auth** | Local use needs no account or API key. |
| **Compatible Clients** | Codex, Claude Code, pi, opencode, Cursor and Claude Desktop. Cursor and Claude Desktop can query the index, but memhole does not import their own chats. |

---

## What It Does

memhole indexes coding-agent transcripts on the user's machine. A new session can find an earlier fix by meaning or exact wording, open the original message and check what changed afterward. For example, an agent debugging an upload error can retrieve the configuration change that fixed it in a Codex session and check whether a later discussion reversed it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “memhole saves your chats on your PC word for word so any agent can search them and pull up what was actually said, with the date.” [README](https://github.com/nanafy/memhole/blob/master/README.md) |
| **Agent-specific primitive** | A search can return dated sentences from several agents' sessions. The caller can then open the full turn or request whole messages within a [20 KiB reply budget](https://github.com/nanafy/memhole/blob/master/docs/BENCHMARKS.md#whole-messages-on-longmemeval-s). |
| **Autonomy-compatible control plane** | Once the user enables hooks, Codex indexes replies and opens the next chat with a timeline. The agent can follow up on its own. |
| **M2M integration surface** | The [local MCP server](https://github.com/nanafy/memhole#set-it-up), CLI and coding-agent plugins expose the same history. |
| **Identity / delegation** | Source agent and session identify where a turn came from. Local access depends on the permissions of the process running memhole. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`memory_search`** | Find transcript passages by meaning or exact words across supported agents. |
| **`memory_zoom`** | Open a matching message with the turns around it. |
| **`memory_timeline`** | Trace a decision from the earliest discussion to later changes. |
| **`memory_about`** | Connect a file, line, ticket or pull request to Git history and the chats that mentioned it. |

---

## Autonomy Model

1. With hooks enabled, Codex starts a session with the previous session's timeline.
2. The agent searches for the failing test and opens the matching turn to recover the exact command.
3. It checks later messages for a change of plan and compares the result with the working tree.
4. The hook indexes the next reply so another session can pick up the investigation.

---

## Identity and Delegation Model

- **Local boundary.** The index is a local [SQLite database](https://github.com/nanafy/memhole/blob/master/core/db.ts). The MCP server runs as a local OS process with the user's file permissions. Clients connected to the same index share that boundary.
- **Attribution.** A transcript turn records its source agent, project, session, speaker, timestamp and file path. These fields identify the source of a result. They grant no delegated credentials or separate access rights to each agent.
- **Review.** The user can inspect the original conversation. The transcript records what was said and does not certify that a command ran.
- **Sync.** Users can opt into a [self-hosted sync server](https://github.com/nanafy/memhole#everything-else-it-does) to share the index across machines.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `memhole mcp` over stdio |
| CLI | `npm i -g memhole` installs the local command. |
| Plugins and hooks | Claude Code and Codex can load session timelines and index new replies. |

---

## Human-in-the-Loop Support

The user installs the plugin or configures the MCP client. Routine searches can run unattended once the client permits them. The user can review repeated instructions before saving them as a skill, rule or note.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **ripgrep over chat logs** | Text matches alone do not rank paraphrases or reconstruct dated turns across different transcript formats. |
| **Manual handoff notes** | Someone has to select and rewrite each decision. A later agent cannot recover an omitted exchange from the notes alone. |

---

## Use Cases

- **Recover a fix.** Find the earlier upload failure and open the turn that named the working server setting.
- **Check a reversal.** Read dated decisions about a cache migration before acting on an older recommendation.
- **Switch agents.** Resume a debugging session in another client with the original test command and its context.
