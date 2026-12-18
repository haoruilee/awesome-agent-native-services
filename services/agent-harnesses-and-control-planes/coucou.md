# Coucou

> **"A tiny friend that lives in your Mac's notch — or at the top of your screen on Windows and Linux — and keeps an eye on your AI coding agent sessions. And now on your phone too: iPhone and Android."**

| | |
|---|---|
| **Website** | https://louis-cfm.github.io/coucou/ |
| **Docs** | https://github.com/Louis-CFM/coucou/blob/main/docs/AGENTS.md |
| **GitHub** | https://github.com/Louis-CFM/coucou |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/Louis-CFM/coucou?style=social)](https://github.com/Louis-CFM/coucou) |
| **Classification** | `agent-native` |
| **Track** | Operator-surface track |
| **Category** | [Agent Harnesses & Operator Surfaces](README.md) |
| **License** | MIT (code; Coucou name, Mochi character, and sounds remain © Louis Raillé) |
| **Latest-month signal** | Checked 2026-12-18: [louis-cfm.github.io/coucou](https://louis-cfm.github.io/coucou/) and [Louis-CFM/coucou](https://github.com/Louis-CFM/coucou) return HTTP 200. MIT (code), 7,704 stars, pushed 2026-12-15, latest release `v0.10.0` (2026-12-04). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://louis-cfm.github.io/coucou/

---

## Official Repo

https://github.com/Louis-CFM/coucou

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Hook / Socket Operator Surface ⚠️ — human-facing desktop and mobile companion requiring local app installation and agent hook configuration (optional Coucou Cloud for remote background Mochis is $9/month on your own Anthropic key).

**Quickest verified path:**

Install the Coucou release for macOS, Windows, Linux, iOS, or Android from [`Louis-CFM/coucou/releases`](https://github.com/Louis-CFM/coucou/releases), enable agent hooks inside Coucou, or route third-party agent hooks via the relay with `coucou_agent`:

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "type": "command", "command": "/path/to/nb-hook --agent my-tool" }
    ]
  }
}
```

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. Third-party hook integration is documented in [`docs/AGENTS.md`](https://github.com/Louis-CFM/coucou/blob/main/docs/AGENTS.md), and macOS session indexing uses `npm install -g coucou-brain`.

Search community skills: `npx clawhub@latest search coucou`. See https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ No MCP server. Coucou connects to coding agents through native hook relays and newline-delimited JSON over a local Unix domain socket (`nb.sock` / `coucou.sock`, forwardable over SSH via `COUCOU_SOCKET`) or Windows named pipe (`\\.\pipe\coucou-<user-SID>`).

---

## What It Does

Coucou is an open-source (MIT code) desktop and mobile operator companion built around the Mac notch (or top screen pill on Windows/Linux) and iPhone/Android Lock Screen / Dynamic Island. It watches live coding-agent sessions across Claude Code, Cursor, Codex, Gemini CLI, Antigravity, Copilot CLI, Muse Code, OpenCode, Amp, Hermes, and Claude Desktop, showing step-by-step file reads, edits (`+N -M` diffs), and session status per agent pill.

For Claude Code and Codex, Coucou surfaces interactive permission requests (`Allow / Deny / Always`) and `AskUserQuestion` prompts directly in the notch or on the phone, tracks 5-hour and weekly Claude/Codex plan usage limits, indexes Claude sessions locally (`coucou-brain`), and runs scheduled or repo-triggered "Mochi" sub-tasks locally or on Coucou Cloud ($9/month using the operator's own Anthropic key) that stage draft PRs or reviews for human confirmation. Alongside agent operations, the Mac app also bundles local Parakeet voice dictation, a call notetaker, and a read-only crypto portfolio pill.

---

## Why It Is Agent-Native

Coucou qualifies under the **Operator-Surface Track** (narrow exception for purpose-built live agent supervision tools):

| Criterion | Evidence |
|---|---|
| **Agent-operations-first** | README: *"keeps an eye on your AI coding agent sessions... Approve permissions, watch your agents work... tells you the moment Claude Code needs you."* ([GitHub](https://github.com/Louis-CFM/coucou)) |
| **Agent-specific live state** | Continuously interprets hook events, live file edit tickers (`+N -M` diffs), `PermissionRequest` / `AskUserQuestion` prompts, Claude/Codex plan quota windows, and session memory (`coucou-brain`) |
| **Session attribution** | Maps every event to a concrete `session_id` and `coucou_agent` pill (`^[a-z0-9-]{1,24}$`), with terminal-window jump on macOS |
| **Dedicated operational surface** | Native Mac notch / Windows & Linux pill / iOS Dynamic Island & Android app backed by `nb-hook` / `coucou-hook` relays and Unix socket / named pipe JSON protocol (`COUCOU_SOCKET` for SSH forwarding) |
| **Honest boundary** | Explicitly documents in `docs/AGENTS.md` that `PermissionRequest` approval cards are not yet implemented for third-party `coucou_agent` hooks (only Claude Code and Codex), has no MCP server or Agent Skill, and also bundles non-agent desktop utilities (dictation, notetaker, portfolio pill) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Hook-to-socket relay (`nb-hook` / `coucou-hook`)** | Forwards newline-delimited JSON hook payloads to `nb.sock`, `coucou.sock`, or Windows named pipes (and over SSH via `COUCOU_SOCKET`) |
| **Per-agent session pills (`coucou_agent`)** | Isolates live tool/file tickers and diff views by `session_id` and validated agent tag |
| **Notch & mobile approval cards** | Interactive `Allow / Deny / Always` and multi-select `AskUserQuestion` prompts for Claude Code (and `Allow / Deny` for Codex) |
| **Quota & session memory (`coucou-brain`)** | Displays 5-hour/weekly Claude and Codex plan usage pills and searches indexed local sessions |
| **Repo Mochis** | Local or Cloud ($9/mo) task runners that work in isolated repo copies and wait for human approval before sending replies or merging PRs |

---

## Autonomy Model

```
Coding agent (Claude Code, Codex, Gemini CLI, etc.) runs in terminal or over SSH
    ↓
Agent hook invokes nb-hook / coucou-hook and streams JSON over Unix socket / named pipe
    ↓
Coucou parses session_id, file edits, diffs, and quota usage into the notch & phone UI
    ↓
When Claude Code or Codex requests permission or asks a question, Coucou pops an approval card
    ↓
Operator taps Allow / Deny / Always or picks an option from Mac or iPhone to unblock the agent
```

---

## Identity and Delegation Model

- **Local user socket boundary**: Unix sockets (`~/Library/Application Support/NotchBuddy/nb.sock`, `$XDG_RUNTIME_DIR/coucou.sock`) and Windows named pipes restrict access to the local OS user account.
- **Session attribution**: Hook events carry `session_id` and optional `coucou_agent` names so multiple concurrent agents remain visually separated.
- **Boundary**: Coucou does not mint separate agent credentials or enforce permissions on arbitrary third-party agents (`PermissionRequest` approval cards currently support Claude Code and Codex only, per `docs/AGENTS.md`).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Hook Socket Protocol | Newline-delimited JSON over Unix domain socket (`nb.sock` / `coucou.sock`), Windows named pipe, or SSH tunnel (`COUCOU_SOCKET`) |
| Hook Relays | `nb-hook --agent <name>` (macOS), `coucou-hook` (Linux), `coucou-hook.exe` (Windows) |
| Session Index CLI | `npm install -g coucou-brain` (`brain index`, macOS) |
| Desktop / Mobile UI | macOS, Windows, Linux, iOS, Android native apps |

---

## Human-in-the-Loop Support

Human oversight is the core loop: operators watch live diffs in the notch, approve or deny Claude Code and Codex tool permissions from macOS or iPhone Lock Screen, answer `AskUserQuestion` prompts remotely, jump straight to the active terminal window, and review draft PRs/replies generated by Mochis before anything is published.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic OS notification daemons** | Show passive text alerts with no file-diff ticker, `Allow/Deny/Always` hook feedback loop, `AskUserQuestion` choices, or Claude/Codex quota pills |
| **System resource monitors (htop, Activity Monitor)** | Report CPU/RAM per PID without understanding coding-agent `session_id`s, tool calls, permission hooks, or rollout memory |
| **Static desktop status widgets** | Cannot relay interactive approval decisions back into a blocked local or SSH-forwarded coding-agent hook |

---

## Use Cases

- **Away-from-keyboard approvals** — approve Claude Code or Codex tool permissions and answer questions from iPhone Lock Screen or Dynamic Island while walking away from the desk
- **Multi-agent notch monitoring** — track simultaneous Claude Code, Codex, Gemini CLI, and Antigravity sessions with live file edit diffs and plan-quota headroom
- **Remote SSH agent supervision** — forward remote server agent hooks back to the Mac notch using `COUCOU_SOCKET`
