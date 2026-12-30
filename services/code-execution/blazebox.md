# BlazeBox

> **"Fast, isolated computers for your AI agents."**

| | |
|---|---|
| **Website** | https://blazebox.ai |
| **Docs** | https://blazebox.ai/docs |
| **GitHub** | No public repository for the hosted service (serves the API of the open-source [OpenSandbox](https://github.com/opensandbox-group/OpenSandbox)) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Region** | Single region (India) |
| **Disclosure** | Entry proposed and drafted by an employee of E2E Networks Ltd., which builds and operates BlazeBox |
| **Latest-month signal** | Checked 2026-12-29: [homepage](https://blazebox.ai), [features](https://blazebox.ai/features), [quickstart](https://blazebox.ai/docs/quickstart) and [llms.txt](https://blazebox.ai/llms.txt) returned HTTP 200. GET [https://api-in.blazebox.ai/v1/sandboxes](https://api-in.blazebox.ai/v1/sandboxes) without a key returned HTTP 401 `Missing API key` |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://blazebox.ai

---

## Official Repo

BlazeBox's hosted control plane has no public repository, and there is no BlazeBox-specific SDK. Clients are the open-source SDKs and tools of the OpenSandbox project:

- https://github.com/opensandbox-group/OpenSandbox

This listing is not the already-cataloged [OpenSandbox](opensandbox.md). OpenSandbox is open-source software you run yourself; BlazeBox is a managed service that serves its API.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** OpenSandbox SDK or CLI ⚠️ — a person signs up and creates a project API key first

1. A person signs up in the [BlazeBox console](https://console.blazebox.ai/sign-up), creates an API key, and copies a template ID from the Templates page.
2. Point an OpenSandbox SDK at BlazeBox:

```bash
pip install opensandbox
export OPEN_SANDBOX_DOMAIN=api-in.blazebox.ai
export OPEN_SANDBOX_API_KEY=bbin_...
```

```python
from datetime import timedelta
from opensandbox import SandboxSync
from opensandbox.config import ConnectionConfigSync

cfg = ConnectionConfigSync(protocol="https")
sb = SandboxSync.create_from_template(
    "btpl_...", timeout=timedelta(minutes=10), connection_config=cfg,
)
print(sb.commands.run("python3 -c 'print(6 * 7)'").text)  # 42
sb.kill()
```

Full steps, including the `osb` CLI and TypeScript: https://blazebox.ai/docs/quickstart

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search blazebox`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ⚠️ Not published as a hosted BlazeBox server.

The OpenSandbox project publishes its own MCP server, which runs locally over stdio and connects to an OpenSandbox server address. BlazeBox's site lists it as a compatible tool.

| Detail | Value |
|---|---|
| **MCP Docs** | https://open-sandbox.ai/sdks/mcp |
| **Transport** | stdio (local install) |
| **Auth** | BlazeBox project API key |

---

## What It Does

BlazeBox gives each AI agent its own sandbox to run code, install packages and serve apps. Each sandbox is a microVM with its own kernel and no public IP. Sandboxes from templates run on Firecracker and start warm from a memory snapshot; sandboxes from container images run on Kata Containers.

Agents run shell commands with streamed output, keep background jobs and shell sessions, and read and write files. Pausing a template sandbox saves its memory and disk, and resuming carries on with its processes still running. Outbound rules work by domain, wildcard domain or IP address and can change while the sandbox runs. The Credential Vault adds API keys to approved outbound requests, so code in the sandbox never holds them.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | *"BlazeBox gives each AI agent its own sandbox to run code, install packages and serve apps"* ([llms.txt](https://blazebox.ai/llms.txt)) |
| **Agent-specific primitive** | One microVM per agent sandbox, pause and resume with memory between agent turns, and a Credential Vault that keeps API keys away from agent-written code ([features](https://blazebox.ai/features)) |
| **Autonomy-compatible control plane** | After one-time setup by a person, agents create, use, pause, resume and delete sandboxes through the API with no approval per action. Sandbox timeouts, fixed sizes and outbound rules set the limits ([quickstart](https://blazebox.ai/docs/quickstart), [features](https://blazebox.ai/features)) |
| **M2M integration surface** | OpenSandbox-compatible API; OpenSandbox SDKs for Python, TypeScript, Java/Kotlin, C# and Go; `osb` CLI; `llms.txt` and `llms-full.txt` |
| **Identity / delegation** | **Honest boundaries:** API keys belong to a project, not to an individual agent. Sign-up and key creation need a person. The service runs in one region (India), and its hosted control plane has no public repository |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Template sandbox** | Firecracker microVM started warm from a template's memory snapshot |
| **Image sandbox** | Sandbox started from a container image, isolated with Kata Containers |
| **Pause / Resume** | Saves a template sandbox's memory and disk; compute billing stops until it resumes |
| **Outbound rules** | Allow by domain, wildcard domain or IP address, and change the rules while the sandbox runs |
| **Credential Vault** | Binds a key to hosts, and optionally to methods and paths, and adds it to matching requests outside the sandbox |
| **Commands and sessions** | Streamed commands, background jobs and shell sessions that keep their state |

---

## Autonomy Model

1. A person signs up, creates a project API key and picks a template (one time).
2. The agent or its runtime creates a sandbox with a timeout through an OpenSandbox SDK or the `osb` CLI.
3. The agent sets outbound rules, runs commands, and reads and writes files.
4. Between turns, the agent pauses the sandbox and later resumes it where it stopped.
5. The agent deletes the sandbox when the task ends. If it does not, the timeout deletes it.

---

## Identity and Delegation Model

- **Project-scoped API keys**: every call uses a key that belongs to one project. BlazeBox does not issue per-agent identities or delegated user-to-agent tokens.
- **Credential isolation**: Credential Vault keys are added to matching outbound requests outside the sandbox.
- **Attribution**: the console shows sandboxes, usage and cost by project, not by agent.
- **Human setup**: sign-up and API key creation happen in the console.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api-in.blazebox.ai/v1` (OpenSandbox-compatible; key in the `OPEN-SANDBOX-API-KEY` header) |
| **SDKs** | OpenSandbox's Python, TypeScript, Java/Kotlin, C# and Go SDKs |
| **CLI** | OpenSandbox's `osb` (`pip install opensandbox-cli`) |
| **Machine-readable docs** | https://blazebox.ai/llms.txt and https://blazebox.ai/llms-full.txt |

---

## Human-in-the-Loop Support

A person handles sign-up and API key creation. In the console, team members can open a terminal in a running sandbox, browse its files and change its network rules. BlazeBox does not document a built-in approval gate; the calling agent harness must provide one if needed.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **AWS EC2 / generic cloud VM** | Built for long-lived servers managed by people; has no sandbox API for agent runs and no built-in way to keep API keys away from agent-written code |
| **Plain Docker containers** | Share the host kernel by default, and leave lifecycle, outbound rules and credential handling to the operator |

---

## Use Cases

- **Coding agents** — clone a repository, install its dependencies and run its tests in a separate sandbox
- **Running AI-written code** — execute model-generated scripts and return the result to the application
- **Long tasks with waits** — pause between turns and resume with memory and processes intact
- **Calling APIs without exposing keys** — let agent-written code use a third-party API through the Credential Vault
