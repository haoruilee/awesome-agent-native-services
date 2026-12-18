# Floo

> **"Cloud infrastructure for agents."**

| | |
|---|---|
| **Website** | https://getfloo.com |
| **Docs** | https://getfloo.com/docs/guides/mcp |
| **GitHub** | https://github.com/getfloo/floo-cli |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/getfloo/floo-cli?style=social)](https://github.com/getfloo/floo-cli) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |

---

## Official Website

https://getfloo.com

---

## Official Repo

The hosted service is closed source. The CLI, plugin manifests, and Agent Skills are public at https://github.com/getfloo/floo-cli (MIT), and the Python sandbox SDK is published on PyPI as [`floo-sandbox`](https://pypi.org/project/floo-sandbox/).

---

## How to Use (Agent Onboarding)

**⚠️ Requires a one-time human setup.** A person creates a Floo account and API key (or completes OAuth sign-in in the browser) once; after that the agent operates sandboxes and apps on its own through the SDK, the CLI, the API, or MCP.

```
# MCP (Streamable HTTP, OAuth or Bearer API key):
claude mcp add --transport http floo https://api.getfloo.com/mcp

# SDK / REST (API key):
pip install floo-sandbox  # then set FLOO_API_KEY and create a Sandbox (see below)
```

```python
import floo_sandbox as modal

app = modal.App.lookup("my-agent", create_if_missing=True)
sandbox = modal.Sandbox.create(app=app, image=modal.Image.debian_slim(), timeout=600)

sandbox.filesystem.write_text('print("hello from Floo")', "/tmp/hello.py")
process = sandbox.exec("python3", "/tmp/hello.py")
print(process.stdout.read())

sandbox.terminate()
```

---

## Agent Skills

**Status:** ✅ Available

Floo publishes its documentation skill at [`https://getfloo.com/docs/skill.md`](https://getfloo.com/docs/skill.md) and installs it via the `floo` CLI ([CLI docs](https://getfloo.com/docs/cli/skills.md)):

```bash
floo skills install --path .claude/skills/floo
```

Workflow-specific skills and plugin manifests are also published in [`getfloo/floo-cli`](https://github.com/getfloo/floo-cli) (MIT):

```bash
npx skills add getfloo/floo-cli
```

| Skill | What It Teaches the Agent |
|---|---|
| `floo` (`docs/skill.md`) | Configure `floo.app.toml`, run the CLI or `/v1` API, provision Postgres/Redis/Storage, promote releases, and debug deploys |
| `deploy-to-floo` | Deploy and share apps or internal tools with managed Postgres, sign-in, and scheduled jobs |
| `floo-postgres` | Provision and inspect managed Postgres databases |
| `floo-scheduled-jobs` | Configure and manage scheduled cron jobs |
| `floo-team-sign-in` | Set up team authentication and role-based access |
| `host-internal-tool` | Host internal tools with RBAC and approval controls |
| `migrate-to-floo` | Migrate existing apps onto Floo |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://api.getfloo.com/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth, or `Authorization: Bearer` with the user's Floo API key (`FLOO_KEY`) |
| **Tools** | 31 tools covering orgs/apps, GitHub setup, file editing, deploy planning/status/rollbacks, Postgres/env/logs, spend caps, and `/v1` or app API calls |
| **MCP Docs** | https://getfloo.com/docs/guides/mcp |
| **Compatible Clients** | Claude, Claude Code, Cursor, VS Code, Codex, any MCP client |

---

## What It Does

Floo runs isolated code-execution sandboxes for agents through its API and the `floo-sandbox` Python SDK. A sandbox's files live in a workspace, so reading and editing them needs no machine; a micro-VM attaches when a command runs and lets go once the sandbox goes idle, and the sandbox keeps its files, environment, and id between machines. The SDK mirrors Modal's Python `Sandbox` API, so a program written for Modal runs after changing its import to `import floo_sandbox as modal` and signing in with a Floo key.

The same account also runs the agent's production web apps: hosting, managed Postgres, sign-in for people and agents, scheduled jobs, file storage, secrets/env, and logs, all managed through the remote MCP server and API. An agent can prototype in a sandbox and then deploy the result as a real app without switching platforms.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1: *"Cloud infrastructure for agents."* (https://getfloo.com); [llms.txt](https://getfloo.com/llms.txt): *"Build, launch and run apps with AI. Your agent builds the app. Floo runs it, watches it, and tells your agent when it breaks."*; the sandbox SDK summary is *"Sandboxes for AI agents on floo: files that need no machine, and a micro-VM only while a command runs"* (https://pypi.org/project/floo-sandbox/) |
| **Agent-specific primitive** | Per-agent sandbox whose files persist with no machine attached, with a micro-VM that attaches only while a command runs; agent-managed app deploys through MCP tools |
| **Autonomy-compatible control plane** | Agents create, exec in, and terminate sandboxes, and deploy and operate apps, via SDK/API/MCP with no per-action human confirmation |
| **M2M integration surface** | Remote MCP server (Streamable HTTP, 31 tools), REST API, Python SDK (`floo-sandbox`), `floo` CLI, Agent Skills |
| **Identity / delegation** | API keys are scoped to an org; a person's key acts in the org named by `FLOO_ORG_ID`, and sign-in exists for both people and agents |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sandbox** | Isolated execution environment created, exec'd in, and terminated by the agent (`Sandbox.create`, `sandbox.exec`, `sandbox.terminate`) |
| **Workspace files** | Sandbox files persist and are readable/editable with no machine running |
| **Micro-VM on demand** | A micro-VM attaches while a command runs and detaches when the sandbox goes idle |
| **Image** | Sandbox base image, e.g. `Image.debian_slim()` |
| **App** | A production web app the agent deploys and runs on Floo, with Postgres, auth, cron, and storage |
| **Secret / Volume** | Env secrets and persistent volumes attachable to sandboxes and apps |

---

## Autonomy Model

```
Agent decides it needs to run code
    ↓
Agent creates a sandbox via the SDK, API, or MCP tools
    ↓
Agent writes files to the workspace (no machine needed)
    ↓
Agent execs commands; a micro-VM attaches for the run
    ↓
Agent reads stdout/stderr, iterates, or deploys the result as an app
    ↓
Agent terminates the sandbox when the task is complete
```

No human provisions compute, and the same credentials carry the agent from sandbox prototype to a deployed production app.

---

## Identity and Delegation Model

- API key authentication (`FLOO_API_KEY` for the SDK; OAuth or Bearer `FLOO_KEY` for MCP), scoped to an org
- A key belonging to one org acts in that org; a person's key names its org with `FLOO_ORG_ID`
- Sign-in is modeled for both people and agents, so agent actions are attributable separately from the person's
- Sandbox ids attribute execution to a specific agent session

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Python SDK | `pip install floo-sandbox`, then `import floo_sandbox as modal` (Modal-compatible `Sandbox` API) |
| MCP | Remote Streamable HTTP at `https://api.getfloo.com/mcp`, 31 tools, OAuth or Bearer API key |
| CLI & Skills | `floo` CLI ([`getfloo/floo-cli`](https://github.com/getfloo/floo-cli)) with `floo skills install --path .claude/skills/floo` and `npx skills add getfloo/floo-cli` |
| REST API | Sandbox lifecycle and code execution, plus app hosting, Postgres, auth, scheduled jobs, and storage |

---

## Human-in-the-Loop Support

None required for sandbox or app operations. A person creates the account and API key once and can review deploys, logs, and usage afterward; day-to-day execution is agent-driven.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Docker (self-hosted)** | Developer manages container lifecycle and hosts; no agent-controlled API, no files-without-a-machine workspace |
| **subprocess (local)** | Runs on the host machine, dangerous for AI-generated code, no isolation |
| **Generic cloud VMs** | Human-provisioned compute with no agent session model and no path from sandbox to a deployed app |
| **Human-facing IDE sandboxes** | Built for a person editing in a browser, not for an agent calling an execution API |

---

## Use Cases

- **Coding agents** - agent generates code, runs it in a sandbox, iterates on the output, then deploys the result as a production app on the same platform
- **Data analysis agents** - agent writes analysis scripts to the workspace and execs them in an isolated micro-VM
- **Internal tools** - agent builds a small web app with Postgres, auth, and scheduled jobs and runs it in production through MCP
- **Benchmark and RL environments** - sandboxes as isolated, API-controlled execution environments for agent tasks
