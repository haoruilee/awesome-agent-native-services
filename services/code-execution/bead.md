# bead

> **"Cloud sandboxes and Linux computers for AI agents"**

| | |
|---|---|
| **Website** | https://bead.run |
| **Docs** | https://docs.bead.run |
| **GitHub** | No public service repository |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |

## Official Website

https://bead.run

## Official Repo

bead is a hosted service with no public service repository. The service works with the official E2B SDKs. See the [compatibility guide](https://docs.bead.run/e2b-compatibility).

## How to Use (Agent Onboarding)

**Interaction pattern:** ⚠️ CLI installation and organization key required

⚠️ The setup guide is available at https://bead.run/SKILL.md. Getting started requires installing the CLI and obtaining an organization key with `bead enroll`.

```bash
curl -fsSL https://bead.run/install.sh | bash
bead enroll
```

Follow the [setup guide](https://docs.bead.run/skill.md) to activate trial credit or use a funded organization. After setup, an agent can create a short-lived sandbox, run a command, and delete the sandbox through the CLI.

## Agent Skills

**Status:** ✅ Available

Install the skill for Claude Code with the following commands. See the [Agent Skill guide](https://docs.bead.run/agent-skill) for other clients.

```bash
mkdir -p .claude/skills/bead/references
curl -fsSL https://bead.run/SKILL.md -o .claude/skills/bead/SKILL.md
for ref in onboarding operations worktrees agents ci; do
  curl -fsSL "https://bead.run/references/$ref.md" -o ".claude/skills/bead/references/$ref.md"
done
```

| Skill | What It Teaches the Agent |
|---|---|
| [bead](https://bead.run/SKILL.md) | Set up access, run commands, transfer files, and manage the sandbox lifecycle |

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Server and setup** | [bead MCP documentation](https://docs.bead.run/bead-mcp) |
| **Transport** | Hosted Streamable HTTP at https://api.bead.run/mcp or local `bead-mcp` over stdio |
| **Auth** | Organization key in the `X-API-Key` header for HTTP or `BEAD_API_KEY` for stdio |
| **Compatible clients** | Claude Code, Cursor, and VS Code |

## What It Does

bead provisions isolated Linux microVMs for agent tasks. Agents can execute commands, work with files, pause and resume a machine, or fork a running state to try multiple approaches. bead is a separate service from [Beads](../memory-and-state/beads.md), which is listed under Memory & State.

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “Cloud sandboxes and Linux computers for AI agents” ([homepage](https://bead.run)) |
| **Agent-specific primitive** | Agents can use timeout-bound machines for individual tasks, preserve a running state, and fork it for independent attempts ([persistence](https://docs.bead.run/sandbox/persistence), [forks](https://docs.bead.run/sandbox/fork)) |
| **Autonomy-compatible control plane** | After organization setup, agents create, use, pause, resume, snapshot, fork, and delete sandboxes through machine interfaces. Each sandbox has a lifetime, and usage draws on prepaid credit ([API](https://docs.bead.run/api-reference/introduction), [pricing](https://bead.run/pricing)) |
| **Machine-to-machine integration surface** | Structured CLI, HTTP API, official E2B SDK compatibility, and hosted or local MCP ([E2B compatibility](https://docs.bead.run/e2b-compatibility), [MCP](https://docs.bead.run/bead-mcp)) |
| **Identity / delegation** | Access uses an organization key and machines belong to the creating organization. The public documentation does not establish distinct agent identities, a user-to-agent delegation model, or a per-agent audit trail ([API keys](https://docs.bead.run/api-key)) |

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sandbox** | Isolated Linux microVM with an explicit lifetime |
| **Command and files** | Run commands and move files within a sandbox |
| **Pause / resume** | Preserve disk, memory, and running processes for later use |
| **Snapshot / fork** | Save machine state or start independent machines from a prepared state |

## Autonomy Model

1. Install the CLI and enroll an organization. Use available trial or prepaid credit.
2. Create a sandbox with a timeout, then run commands and exchange files.
3. Pause to keep the running state, or fork it for independent attempts.
4. Delete the sandbox after use. By default it is deleted at its deadline. A sandbox configured for auto-pause pauses at the deadline instead.

## Identity and Delegation Model

- The organization key authenticates the calling application.
- Sandboxes are isolated by machine and belong to the organization that created them.
- There is no documented per-agent identity, delegation model, or per-agent audit trail.

## Protocol Surface

| Interface | Detail |
|---|---|
| **CLI** | `bead` for commands, files, and machine lifecycle |
| **HTTP API** | [bead API reference](https://docs.bead.run/api-reference/introduction) |
| **Python and TypeScript SDKs** | [Official E2B SDKs configured for bead](https://docs.bead.run/e2b-compatibility) |
| **MCP** | [Hosted Streamable HTTP and local stdio](https://docs.bead.run/bead-mcp) |

## Human-in-the-Loop Support

After organization setup, sandbox operations run without per-operation approval. Applications that require human approval can enforce it before issuing a command or tool call.

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **General-purpose cloud VM** | A typical VM is provisioned for long-lived use. bead exposes an explicit task lifetime and running-state forks through interfaces an agent can call directly. |

## Use Cases

- **Run generated code** — Execute and inspect code in a time-bound Linux environment.
- **Repeat tests from a shared baseline** — Fork a prepared sandbox and run separate test attempts.
- **Continue interrupted work** — Pause and resume a running sandbox with its state intact.
