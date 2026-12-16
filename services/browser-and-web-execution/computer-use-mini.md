# Computer Use Mini

> **"One ~8 MB Rust MCP server for controlling your real signed-in Chrome, desktop GUI, persistent PTY shells, and filesystem across Windows, Linux, and macOS."**

| | |
|---|---|
| **Website** | https://joenayer.github.io/computer-use-mini/ |
| **GitHub** | https://github.com/joenayer/computer-use-mini |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/joenayer/computer-use-mini?style=social)](https://github.com/joenayer/computer-use-mini) |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |

---

## Official Website

https://joenayer.github.io/computer-use-mini/

---

## Official Repo

https://github.com/joenayer/computer-use-mini

---

## How to Use (Agent Onboarding)

**Onboarding type:** Local install (not zero-step URL onboarding). Requires installing the local `mini-mcpd` binary, loading the companion Chrome MV3 extension, and creating a per-agent capability URL in the local Control Center (`/ui`).

```bash
# macOS / Linux (Homebrew)
brew install joenayer/tap/computer-use-mini

# Windows (Scoop)
scoop bucket add joenayer https://github.com/joenayer/scoop-bucket
scoop install computer-use-mini
```

**URL Onboarding:** ⚠️ Requires local binary install, Chrome MV3 extension setup, and an operator-minted capability URL before connecting an agent.

---

## Agent Skills

**Status:** ⚠️ No dedicated ClawHub skill verified in this entry. See `docs/USE_CASES.md` and `plugins/` in the upstream repository for Claude Code, Codex, Cursor, and Gemini CLI manifests.

---

## MCP

**Status:** ✅ Streamable HTTP MCP server (`2025-06-18`) exposing 21 strict-schema tools (`< 5,000` estimated schema tokens) across browser, desktop GUI, persistent PTY, shell, filesystem, and compound `batch` orchestration.

---

## What It Does

Computer Use Mini (`mini-mcpd`) gives AI agents access to a user's real signed-in Chrome browser (via a Manifest V3 extension with CDP fallback), background desktop GUI, persistent PTY shells, and local filesystem through one zero-`unsafe` Rust binary with zero Node, Python, or Docker runtime required.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Official README positions the server directly for AI agents connecting over Streamable HTTP MCP (`2025-06-18`). |
| **Agent-specific primitives** | Semantic ARIA+DOM snapshots with compact numeric refs (`[N]`), `since="latest"` incremental DOM diffs, cross-origin iframe piercing (`[f<id>:<N>]`), stale-ref auto-recovery, and per-agent color-coded tab groups. |
| **Autonomy-compatible control plane** | Agents invoke all 21 tools unattended within operator-defined policy gates (`Off` / `RO` / `Scoped` / `Full`), pausing only when `action="ask_user"` or a 2FA handoff is triggered. |
| **M2M integration surface** | Streamable HTTP MCP server with compound `batch` step chaining (`${{steps.<id>.<field>}}`) and strict JSON Schemas. |
| **Identity / delegation** | Each agent connects with its own constant-time capability URL, per-tool policy matrix, symlink-aware Protected Path Guard, and local `audit.jsonl` log. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Compact browser snapshots & diffs** | `browser_snapshot` with numeric refs (`[N]`) and `since="latest"` incremental diffs |
| **Scoped capability URLs** | Isolated per-agent MCP URLs with live zero-restart tool gating via `/ui` |
| **Human-in-the-loop takeover** | Floating Chrome Control Pill (`Working...` / `Take control` / `Done`) for 2FA and CAPTCHAs |
| **Local audit log** | Structured `audit.jsonl` recording tool invocations and policy decisions |

---

## Autonomy Model

```
Operator installs mini-mcpd + Chrome MV3 extension locally
  ↓
Operator mints a scoped per-agent capability URL in /ui
  ↓
Agent connects over Streamable HTTP MCP (2025-06-18)
  ↓
Agent drives browser, PTY, desktop, and FS within policy gates
  ↓
Operator can click Take control for 2FA/CAPTCHAs, then Done to resume
```

---

## Identity and Delegation Model

- **Agent session identity** is enforced per constant-time capability URL minted in `/ui`.
- **Delegation controls** include per-tool policy levels (`Off`, `RO`, `Scoped`, `Full`), symlink-aware Protected Path Guard, and Protected Infra Guard.
- **Audit trail** is written locally to `audit.jsonl`.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Primary surface** | Local Streamable HTTP MCP (`2025-06-18`) + Chrome MV3 extension / CDP fallback |
| **Repository** | https://github.com/joenayer/computer-use-mini |
| **MCP** | ✅ (21 tools, `< 5,000` schema tokens) |

---

## Human-in-the-Loop Support

Normal operation proceeds unattended within operator policy limits. When an agent hits 2FA, login approval, or a CAPTCHA, it triggers `action="ask_user"` and the user clicks the floating **Take control** pill in Chrome, completes the step, and clicks **Done**.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Headless Playwright scripts** | Start logged out in blank profiles, steal focus or require manual cookie scripting, and lack per-agent capability URLs or audit logs. |
| **Generic desktop automation** | Operate via slow full-screen screenshots without compact semantic DOM refs, incremental diffs, or scoped MCP tool gating. |

---

## Use Cases

- Extracting data from signed-in SaaS dashboards without re-login loops or bot-wall blocks
- Background dev-server verification combining persistent PTYs with live Chrome console/network checks
- Multi-agent local workstations where each agent receives a scoped capability link and audit trail
