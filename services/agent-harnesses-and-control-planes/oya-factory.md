# Oya Factory

> **"It’s 2026. Still shipping with one agent?"**

| | |
|---|---|
| **Website** | https://oyafactory.com/ |
| **Docs** | https://github.com/oya-browser/keel#readme |
| **GitHub** | https://github.com/oya-browser/keel |
| **Classification** | `agent-native` |
| **Category** | [Agent Harnesses & Operator Surfaces](README.md) |
| **License** | MIT |
| **Verified at** | 2026-12-15 |
| **URL onboarding** | ⚠️ Requires human setup. See onboarding below. |
| **Disclosure** | [Proposed by a project maintainer](https://github.com/haoruilee/awesome-agent-native-services/issues/415). |

## Official Website

https://oyafactory.com/

## Official Repo

https://github.com/oya-browser/keel

Checked 2026-12-15: this repository returns HTTP 200. oyafactory.com links to it and to https://github.com/oya-browser/keel-releases/releases/latest, which redirects to tag v0.4.145. The previous GitHub organization name OyadotAI returns HTTP 404.

## How to Use (Agent Onboarding)

**Interaction pattern:** Desktop installation and session-scoped MCP

Install the [desktop release](https://github.com/oya-browser/keel-releases/releases/latest), open a Git repository, and start a lane with a configured coding provider. The app starts a daemon for that project and supplies the agent's local MCP connection. ⚠️ A person installs the app and chooses the repository.

## Agent Skills

**Status:** ✅ Available. The [project team skills](https://github.com/oya-browser/keel/tree/main/crates/keel-generator/src/team/skills) ship with Factory’s team tooling. For example, `code-review` guides a review of a change and `handoff` captures the state needed to continue it.

## MCP

**Status:** ✅ Available. The [MCP component](https://github.com/oya-browser/keel/tree/main/crates/keel-mcp) serves the running session. The [harness configuration](https://github.com/oya-browser/keel/blob/main/crates/keel-harness/src/invocation.rs) supplies a loopback HTTP endpoint and per-session bearer token. A developer starts the session with their configured coding provider, such as Claude Code or Codex.

## What It Does

An operator can follow a coding agent’s transcript, tool activity, and diffs while it works. A lane keeps a task on its own worktree. After a turn, the operator can inspect the changed files, command results, elapsed time, cost, and gate outcome together.

## Why It Is Agent-Native

| Operator-surface criterion | Evidence |
|---|---|
| Agent operations | The [README](https://github.com/oya-browser/keel) describes following live coding-agent sessions, including sessions started outside the app. |
| Live agent-specific state | Tool calls, pending approvals, and gate outcomes tell the operator what the agent did and which decision is waiting. |
| Session attribution | A lane associates a provider session and its worktree with the recorded turns. |
| Dedicated supervisor | A [per-project Rust daemon](https://github.com/oya-browser/keel/tree/main/crates/keel) supervises the agent, worktree, and background jobs. |
| Authority boundary | Local approval rules govern command execution. Provider access comes from the developer's configured credentials. The session token authorizes the local MCP connection. |

## Primary Primitives

| Primitive | Operational role |
|---|---|
| Lane | Isolates the task on a branch and worktree. |
| Turn record | Groups output, changed files, and check results for one agent turn. |
| Approval request | Lets a person allow a command once or for the session, or deny it. |

## Autonomy Model

1. The operator opens a repository and assigns work to a lane.
2. The agent edits the worktree and runs permitted commands. A command that requires approval waits for the operator.
3. The configured checks run and the turn record preserves their results for review.

## Identity and Delegation Model

- The lane and turn identify which session produced a change.
- The provider uses the developer’s credentials. Local MCP access uses a separate session token.
- Approval scope determines whether an allowed command must be approved again.

## Protocol Surface

| Interface | Purpose |
|---|---|
| Desktop and project daemon | Start and observe sessions, review diffs and check results, and manage jobs. |
| Loopback HTTP MCP | Exposes project tools to a supervised coding-agent session. |

## Human-in-the-Loop Support

The operator can inspect a command before allowing it, deny the request, and stop a supervised background job. The resulting diff and gate evidence remain available for review before merging.

## Why Generic Alternatives Do Not Qualify

| Alternative | Difference |
|---|---|
| Terminal multiplexer | Displays processes in panes. Reconstructing which edits, commands, approvals, and checks belonged to one turn requires correlating separate records. |

## Use Cases

- Review two parallel fixes in separate worktrees with their own check results.
- Trace a failed gate back to the commands and changes from that agent turn.
