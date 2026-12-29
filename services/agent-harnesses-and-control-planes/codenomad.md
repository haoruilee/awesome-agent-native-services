# CodeNomad

> **"OpenCode gives you the engine. CodeNomad gives you the workspace."**

| | |
|---|---|
| **Website** | https://codenomad.neuralnomadsai.org/ |
| **Docs** | https://codenomad.neuralnomadsai.org/ |
| **GitHub** | https://github.com/NeuralNomadsAI/CodeNomad |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/NeuralNomadsAI/CodeNomad?style=social)](https://github.com/NeuralNomadsAI/CodeNomad) |
| **Classification** | `agent-native` |
| **Track** | Operator-surface track |
| **Category** | [Agent Harnesses & Operator Surfaces](README.md) |
| **License** | MIT |
| **Latest-month signal** | Checked 2026-12-29: [codenomad.neuralnomadsai.org](https://codenomad.neuralnomadsai.org/) and [NeuralNomadsAI/CodeNomad](https://github.com/NeuralNomadsAI/CodeNomad) return HTTP 200. MIT license, 2,744 stars, latest stable release `v2.1.2` (2026-12-26). |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://codenomad.neuralnomadsai.org/

---

## Official Repo

https://github.com/NeuralNomadsAI/CodeNomad

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local Client / Paired HTTPS Operator Surface ⚠️ (requires local installation and OpenCode `>= 2.6.7`; no zero-install URL onboarding).

**Quickest verified path:**

1. Install OpenCode V2 (`>= 2.6.7`) on the host machine.
2. Download the matching CodeNomad desktop, standalone server (`codenomad-rs`), or mobile build from [`NeuralNomadsAI/CodeNomad` `v2.1.2`](https://github.com/NeuralNomadsAI/CodeNomad/releases/tag/v2.1.2) (also documented at [codenomad.neuralnomadsai.org](https://codenomad.neuralnomadsai.org/)).
3. Launch CodeNomad locally, or pair remote desktop/web/mobile devices over HTTPS with automatic certificate renewal:

```bash
codenomad-rs pair
```

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package.

CodeNomad ships built-in recursive Mission playbooks (`custom`, `debug`, `wayfinder`, `delivery`, `compare`) and requires zero plugin installed inside OpenCode.

Search community skills: `npx clawhub@latest search codenomad`. See https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ No standalone inbound MCP server.

CodeNomad connects natively to OpenCode V2 (`>= 2.6.7`) without installing an OpenCode plugin. Inside active sessions, CodeNomad exposes built-in `codenomad`, `mission`, and per-tab web preview automation tools, while surfacing workspace MCP server status and activation controls in the operator UI.

---

## What It Does

CodeNomad is an open-source (MIT) native Rust desktop, web, and mobile operator surface for OpenCode V2, pairing a GPU-accelerated Rune UI with the standalone `codenomad-rs` server. One Rust codebase targets Windows, macOS, Linux, WebAssembly browsers, Android, and iOS with zero Electron, Chromium shell, or Node.js runtime requirement.

Operators can open local repositories alongside projects hosted on multiple HTTPS-paired remote servers inside the same window's tabs, switch across Git worktrees while moving nested session families cleanly across checkouts, search full stored conversation history, and review inline or split diffs without leaving the workspace.

For long-running work, CodeNomad includes recursive Missions v3 (dependency-aware task trees with coordinators, sub-missions, recurring schedules, event-driven runs, and human decision gates), per-tab web preview automation, Direct threads, and Telegram, Discord, and Slack bridges.

---

## Why It Is Agent-Native

CodeNomad qualifies under the **Operator-Surface Track** (narrow exception for purpose-built live agent supervision tools):

| Criterion | Evidence |
|---|---|
| **Agent-operations-first** | README: *"OpenCode gives you the engine. CodeNomad gives you the workspace."* Built specifically to operate live OpenCode V2 coding-agent sessions across desktop, web, and mobile ([GitHub](https://github.com/NeuralNomadsAI/CodeNomad)). |
| **Agent-specific live state** | Continuously renders live session and sub-agent trees, tool calls, inline/split diffs, permission and question prompts, recursive Mission task state, recurring schedules, Git worktree placement, and workspace MCP status. |
| **Session attribution** | Attributes every transcript, tool call, permission prompt, Mission task, web preview tab, and Git worktree checkout to a concrete OpenCode session identity and backend server. |
| **Dedicated operational surface** | Ships native desktop/web/mobile apps, the `codenomad-rs` HTTP/HTTPS server and CLI (`codenomad-rs pair`), per-tab browser preview automation, Direct threads, and Telegram/Discord/Slack bridges. |
| **Honest boundary** | Requires OpenCode `>= 2.6.7` installed separately; paired HTTPS devices share host app rights until revoked in Settings > Remote Access; macOS builds use ad-hoc signing today; the iOS IPA is unsigned for sideloading; there is no standalone inbound MCP server or `npx skills add` package. Affiliation disclosure: submitted by the CodeNomad maintainer (`@pascalandr`). |

---

## Primary Primitives

| Primitive | Operational role |
|---|---|
| **Multi-backend workspace tabs** | Mix local repositories and HTTPS-paired remote `codenomad-rs` servers in one window |
| **Session families & Git worktrees** | Track nested sub-agent sessions, fork conversations, search full history, and move session families across worktrees |
| **Permission & question dock** | Surface live agent approval requests and structured questions for immediate operator response |
| **Recursive Missions (v3)** | Coordinate dependency-aware task trees, recurring schedules, event runs, and human decision gates |
| **Per-tab web previews** | Bind an isolated web preview and agent automation surface to each workspace tab |
| **Revocable HTTPS pairing** | Pair remote browsers and mobile devices with `codenomad-rs pair` and revoke access in Settings > Remote Access |

---

## Autonomy Model

```
OpenCode V2 (>= 2.6.7) executes coding-agent sessions on the host or remote server
    ->
codenomad-rs exposes live session trees, tool events, diffs, Missions, and previews over HTTP/HTTPS
    ->
Desktop, Web, Android, and iOS clients render state per session, worktree, and backend tab
    ->
Operators answer permission/question prompts, run or schedule Missions, and revoke paired devices anytime
```

---

## Identity and Delegation Model

- **Native backend ownership**: each workspace tab binds to its host or paired remote `codenomad-rs` server and inherits that machine's OpenCode V2 configuration.
- **Revocable HTTPS device pairing**: paired remote devices receive the same rights as the host application until revoked in Settings > Remote Access, with automatic HTTPS certificate renewal.
- **Boundary**: CodeNomad does not mint separate per-agent credentials or enforce sandboxed sub-scopes for paired devices; every paired HTTPS client has full host app rights while authorized.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **CLI & Server** | `codenomad-rs` standalone Rust binary (`codenomad-rs pair`, HTTP/HTTPS API) |
| **Agent Engine** | Native OpenCode V2 protocol client (`>= 2.6.7`, zero OpenCode plugin) |
| **Messaging Bridges** | Direct threads plus Telegram, Discord, and Slack integrations |
| **Clients** | Windows, macOS (ad-hoc signed), Linux, WebAssembly browsers, Android APK, unsigned iOS IPA |

---

## Human-in-the-Loop Support

Operators supervise live agent transcripts, answer permission and question prompts from desktop or phone, inspect full-history search and Git diffs before merging, steer or pause recursive Missions, resolve human decision gates, and manage paired device access from Settings > Remote Access.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic SSH / terminal multiplexers** | Stream raw text panes without structured OpenCode session trees, permission/question docks, recursive Missions, or per-tab web preview automation |
| **Static Git GUIs** | Show diffs and branches without live agent transcripts, sub-agent attribution, tool approvals, or remote HTTPS pairing to running sessions |
| **Model-agnostic system monitors** | Track OS CPU/RAM by PID with no awareness of agent sessions, worktree placement, MCP status, or scheduled Missions |

---

## Use Cases

- **Multi-project desktop and remote supervision** - manage local repos and paired remote servers in one native Rust window with zero Electron overhead
- **Mobile away-from-desk approvals** - inspect active sessions, answer permission prompts and questions, and check diffs over revocable HTTPS pairing
- **Parallel worktrees and recursive Missions** - isolate concurrent agent tasks in Git worktrees and run scheduled or event-driven Missions with human gates
