# DeltaBox Lite

> **"Lightweight, agent-native sandboxing with diff · commit · abort."**

| | |
|---|---|
| **Website** | https://delta-box.github.io |
| **Docs** | https://github.com/delta-box/deltabox-lite/blob/main/docs/protocol.md |
| **GitHub** | https://github.com/delta-box/deltabox-lite |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/delta-box/deltabox-lite?style=social)](https://github.com/delta-box/deltabox-lite) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **License** | Apache-2.0 |
| **Latest-month signal** | Checked 2026-12-18: [delta-box.github.io](https://delta-box.github.io) and [delta-box/deltabox-lite](https://github.com/delta-box/deltabox-lite) return HTTP 200. Apache-2.0, 363 stars, pushed 2026-12-17, latest release `v0.5.1` (2026-12-16). |
| **Verified at** | 2026-12-18 |

---

## Official Website

https://delta-box.github.io

---

## Official Repo

https://github.com/delta-box/deltabox-lite

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI / Local Runtime ⚠️ — requires installing the native `deltabox-lite` runtime locally (`curl`, `npm`, Homebrew, or WinFsp on Windows).

**Quickest verified path:**

```bash
curl -fsSL https://raw.githubusercontent.com/delta-box/deltabox-lite/main/scripts/install.sh | sh
# or via npm:
npm install --global deltabox-lite
```

Coding agents can also be pointed at [`install-prompt.txt`](https://raw.githubusercontent.com/delta-box/deltabox-lite/main/install-prompt.txt) to detect OS support, install `deltabox-lite` (plus companion Pi or DSH integrations), and verify the setup with a disposable smoke test.

---

## Agent Skills

**Status:** ⚠️ Not yet published as an `npx skills add` package. Provides [`install-prompt.txt`](https://raw.githubusercontent.com/delta-box/deltabox-lite/main/install-prompt.txt) for coding-agent installation and companion plugins for Pi (`delta-box/pi-deltabox`) and DeepSeek Harness (`delta-box/dsh-deltabox`).

Search community skills: `npx clawhub@latest search deltabox`. See https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not published as an MCP server. Exposes `deltabox` CLI, a Native Node API, and an optional JSON-RPC over stdio adapter protocol ([`docs/protocol.md`](https://github.com/delta-box/deltabox-lite/blob/main/docs/protocol.md)).

---

## What It Does

DeltaBox Lite (`deltabox-lite`) is an Apache-2.0 standalone sandbox runtime for AI coding agents written in Rust. Rather than spinning up heavy Docker containers or VMs per task, it gives agents a confined native filesystem view — using Sandlock/Landlock/seccomp + DeltaFS FUSE on Linux, Seatbelt + APFS clones/FSEvents on macOS, and WinFsp + MXC process security on Windows — backed by a Commit-Biased Copy-on-Write (CB-CoW) state engine.

Inside a session, an agent executes commands and edits files freely, while every change is tracked as an inspectable checkpoint chain (`diff`, `commit`, `abort`) per task or per tool call. Private modes hide edits from the host workspace until commit, concurrent agent sessions arbitrate publish locks, and an HTTP/HTTPS proxy enforces execution-scoped network allowlists and secret-path denials.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README: *"Lightweight, agent-native sandboxing with diff · commit · abort... deltabox-lite is a standalone sandbox runtime for AI coding agents."* ([GitHub](https://github.com/delta-box/deltabox-lite)) |
| **Agent-specific primitive** | Session-level filesystem `diff`, `commit`, and `abort` checkpoints (including single-command transactions `deltabox run --commit` / `--abort`), review-scope savepoints per tool call, private vs. commit-biased views, and publish-lock arbitration for concurrent agents |
| **Autonomy-compatible control plane** | Agents run commands inside persistent confined sessions without container orchestration, inspect unified diffs (with binary/large-file markers), commit or roll back changes, and operate within bounded storage/network policies |
| **M2M integration surface** | `deltabox` CLI, Native Node API, JSON-RPC over stdio (`docs/protocol.md`), `install-prompt.txt`, and Pi / DSH agent harness plugins |
| **Identity / delegation** | Sessions isolate each agent's writes (with secret-path denials, scrubbed child environments, and execution-scoped network proxy grants that expire when the command finishes) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **CB-CoW filesystem view** | Native FUSE (Linux), APFS clones (macOS), or WinFsp (Windows) overlay keeping agent edits reversible |
| **`diff` / `commit` / `abort`** | Linear checkpoint chain with unified text diffs and per-task or per-tool-call rollback |
| **Single-command transactions** | `deltabox run --commit` / `--abort` commits or discards changes atomically around a single command |
| **Concurrent publish arbitration** | Allows multiple private agent sessions in the same repo with publish-lock coordination |
| **Execution-scoped network & secret policy** | Denies secret paths, scrubs child env vars, and issues temporary proxy host/port grants that expire at command end |

---

## Autonomy Model

```
Agent or harness starts a DeltaBox Lite session (`through` or `private` mode)
    ↓
Agent runs shell commands and writes files inside the confined OS sandbox
    ↓
Host workspace stays protected (or changes remain hidden in private mode)
    ↓
Harness or agent inspects `diff` at task or tool-call savepoints
    ↓
Changes are either `commit`ted to the host or `abort`ed cleanly without git ceremony
```

---

## Identity and Delegation Model

- **Session-level filesystem & process containment**: Each session runs under Linux Sandlock/Landlock/seccomp, macOS Seatbelt, or Windows MXC with scrubbed child environment variables and secret-path denial rules.
- **Scoped network grants**: Execution-scoped proxy approvals restrict destination hosts/ports and expire automatically when the command finishes.
- **Boundary**: Local sandbox runtime operating under the local user's OS process; it does not issue cloud-side cryptographic agent identities.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `deltabox` (`run --commit`, `run --abort`, session `diff`, `commit`, `abort`, `--version`) |
| JSON-RPC | Optional JSON-RPC over stdio adapter protocol ([`docs/protocol.md`](https://github.com/delta-box/deltabox-lite/blob/main/docs/protocol.md)) |
| Node API | Native Node API (`npm install --global deltabox-lite`) |
| Harness Plugins | [`pi-deltabox`](https://github.com/delta-box/pi-deltabox) and [`dsh-deltabox`](https://github.com/delta-box/dsh-deltabox) |

---

## Human-in-the-Loop Support

Humans or parent harnesses can review unified diffs produced by a private or commit-biased session before committing changes to the working tree, or roll back unwanted edits cleanly with `abort`, and approve scoped network hosts per execution.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Plain `git worktree` / `git stash`** | Adds repository ceremony, struggles with untracked/binary/large artifacts, and provides no OS-level Landlock/Seatbelt/network-proxy containment |
| **Docker containers** | Heavyweight image/daemon overhead and coarse bind-mount semantics rather than native APFS/FUSE/WinFsp `diff`/`commit`/`abort` checkpoints per tool call |
| **Raw `sandbox-exec` / `bwrap`** | Isolates execution but has no checkpoint chain, private-view commit arbitration, or agent tool-call savepoints |

---

## Use Cases

- **Reversible coding-agent edits** — let terminal agents run risky refactors, installs, and build scripts inside a private view with one-step `abort`
- **Multi-agent parallel workspaces** — run concurrent agent sessions against one project directory using private sessions and publish-lock arbitration
- **Policy-bounded local execution** — block access to credential paths and restrict outbound hosts/ports during untrusted dependency builds
