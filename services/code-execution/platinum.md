# Platinum

> **"The full-stack agent cloud."**

| | |
|---|---|
| **Website** | https://www.platinum.dev |
| **Docs** | https://www.platinum.dev/llms.txt · https://www.platinum.dev/docs/quickstart · https://www.platinum.dev/auth.md |
| **GitHub** | https://github.com/kortix-ai/platinum |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/kortix-ai/platinum?style=social)](https://github.com/kortix-ai/platinum) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **License** | Source-available under Elastic License 2.0 (`kortix-ai/platinum`) |
| **Disclosure** | Proposed in [issue #469](https://github.com/haoruilee/awesome-agent-native-services/issues/469) by `@kubet` (disclosed self-submission); maintainer-assisted inclusion after 14 days |
| **Latest-month signal** | Checked 2026-12-29: [homepage](https://www.platinum.dev), [llms.txt](https://www.platinum.dev/llms.txt), [auth.md](https://www.platinum.dev/auth.md), and [kortix-ai/platinum](https://github.com/kortix-ai/platinum) (Elastic License 2.0) returned HTTP 200. Unauthenticated `POST https://api.platinum.dev/mcp` returned HTTP 401 (`unauthorized`), confirming the live authenticated MCP endpoint |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://www.platinum.dev

Documentation and discovery: https://www.platinum.dev/llms.txt · https://www.platinum.dev/docs/agents · https://www.platinum.dev/auth.md

---

## Official Repo

https://github.com/kortix-ai/platinum (source-available under the Elastic License 2.0)

---

## How to Use (Agent Onboarding)

**Setup prerequisite:** ⚠️ Requires human account setup — a person creates a scoped API key in the dashboard, runs `pt login`, or completes OAuth 2.1 sign-in in the browser before the agent can provision sandboxes. Usage bills from prepaid credits.

**Interaction pattern:** REST API, TypeScript & Python SDKs, `pt` CLI, and hosted Streamable HTTP MCP (`https://api.platinum.dev/mcp` with OAuth 2.1 or scoped Bearer API key).

```bash
# Authenticate via CLI or scoped Bearer API key, then manage microVM sandboxes
# Hosted MCP endpoint (OAuth 2.1 or Bearer API key):
# https://api.platinum.dev/mcp

# Read machine-readable docs and auth contract:
# https://www.platinum.dev/llms.txt
# https://www.platinum.dev/auth.md
```

---

## Agent Skills

**Status:** ⚠️ Not yet published

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://api.platinum.dev/mcp` |
| **Transport** | Hosted Streamable HTTP |
| **Authentication** | OAuth 2.1 with dynamic client registration or scoped Platinum Bearer API key (`sandboxes:write`, etc.); unauthenticated requests return HTTP 401 `unauthorized` |
| **Auth Docs** | https://www.platinum.dev/auth.md |
| **Compatible Clients** | Claude Code, Cursor, Claude Desktop, and any Streamable HTTP MCP client supporting OAuth 2.1 or Bearer auth |

---

## What It Does

Platinum is a sandbox cloud for AI agents running Cloud Hypervisor microVMs with dedicated kernels on bare metal. It is designed for AI-generated code execution, coding agents, code interpreters, evals, RL rollouts, and app-builder previews.

Each sandbox starts in under a second from a template and persists its disk until deleted. Stopping a sandbox preserves memory and running processes while billing only disk storage, reporting `memory_saved` on stop and `restore: "memory"` or `"disk_only"` on start. Execution, file, and process endpoints accept `?resume=true` to transparently wake a stopped or archived sandbox before running the call. Sandboxes also support disk-only snapshots and forks, idle auto-stop, 7-day auto-archival, hard lifetimes, and an egress proxy that injects organization credentials into allowed outbound hosts so secrets never live inside the untrusted VM.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Platinum is a sandbox cloud for AI agents. Each sandbox is a Cloud Hypervisor microVM with its own kernel, on bare metal." — [llms.txt](https://www.platinum.dev/llms.txt) |
| **Agent-specific primitive** | Sub-second task microVMs with memory-preserving stop/start (`memory_saved` / `restore`), `?resume=true` resume-on-call, disk snapshots/forks, and egress-proxy secret injection |
| **Autonomy-compatible control plane** | Agents autonomously create, run commands/code in, read/write files on, stop, start, archive, snapshot, fork, and delete sandboxes via REST, SDKs, `pt` CLI, or MCP under scoped API keys and prepaid spend caps |
| **M2M integration surface** | REST API, TypeScript and Python SDKs, `pt` CLI, hosted Streamable HTTP MCP (`https://api.platinum.dev/mcp`), `llms.txt`, and `auth.md` (OAuth 2.1 + dynamic client registration) |
| **Identity / delegation** | Scoped API keys (e.g., `sandboxes:write`), OAuth 2.1 dynamic registration, egress-proxy credential injection keeping raw secrets outside the VM, and prepaid credit limits/alerts |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Task MicroVM Sandbox** | Sub-second bare-metal Cloud Hypervisor microVM with its own kernel and persistent disk |
| **Memory-Preserving Stop / Start** | Pause running processes and memory (reporting `memory_saved` and `restore: "memory"` / `"disk_only"`) while billing only disk when stopped |
| **Resume-on-Call (`?resume=true`)** | Automatically wakes a stopped or archived sandbox before executing commands, code, or file/process requests |
| **Snapshots & Forks** | Copy a sandbox disk into a snapshot and cold-boot forked child sandboxes from it |
| **Egress-Proxy Secrets** | Inject organization credentials on allowed outbound hosts without placing raw secrets inside the VM |

---

## Autonomy Model

1. A human operator creates a scoped API key, runs `pt login`, or authorizes an MCP client via OAuth 2.1 and funds prepaid credits with spend limits.
2. The agent creates a microVM sandbox from a template and runs code, shell commands, or file operations via REST, SDK, `pt` CLI, or MCP.
3. Between turns, idle sandboxes stop automatically (retaining memory/processes) and wake seamlessly on the next call via `?resume=true`.
4. The agent can snapshot or fork disk state for parallel branches and delete sandboxes when finished, bounded by key scopes, hard lifetimes, and prepaid spend caps.

---

## Identity and Delegation Model

- Authentication supports OAuth 2.1 with dynamic client registration (`https://www.platinum.dev/auth.md`) and scoped API keys (such as `sandboxes:write`).
- Organization secrets injected through the egress proxy never enter the untrusted sandbox filesystem or environment.
- Billing runs per second from prepaid credits ($0.0324/vCPU-hour + $0.0108/GiB-hour RAM for running sandboxes; disk-only while stopped) with spend limits and alerts; stopped sandboxes archive after 7 days by default.
- The public repository (`kortix-ai/platinum`) is source-available under Elastic License 2.0 rather than an OSI-approved open-source license.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Hosted MCP** | Streamable HTTP at `https://api.platinum.dev/mcp` (OAuth 2.1 or scoped Bearer key) |
| **REST API & SDKs** | REST API with `?resume=true`, plus official TypeScript and Python SDKs |
| **CLI** | `pt` CLI (`pt login`, sandbox lifecycle commands) |
| **Discovery & Auth** | `https://www.platinum.dev/llms.txt`, `https://www.platinum.dev/auth.md` |

---

## Human-in-the-Loop Support

Humans configure prepaid credit budgets, spend alerts, scoped API keys or OAuth 2.1 grants, allowed egress hosts for injected secrets, and hard sandbox lifetimes; runtime sandbox operations proceed autonomously within those bounds.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic cloud VMs (EC2 / GCE)** | Built for long-lived human-administered servers; lack sub-second per-task microVM boot, `?resume=true` wake-on-call with `memory_saved`/`restore` reporting, and egress-proxy secret injection for untrusted agent code |
| **Local Docker containers** | Share the host kernel rather than providing microVM kernel isolation and do not expose managed memory-preserving pause/resume, OAuth 2.1 MCP control planes, or prepaid per-second sandbox budgets |

---

## Use Cases

- **Autonomous coding agents** — spin up isolated microVMs per task, park them with memory intact between turns, and resume on the next tool call.
- **Code interpreters & app previews** — run untrusted model-generated code safely inside dedicated-kernel microVMs with egress-injected credentials.
- **Evals & RL rollouts** — fork disk snapshots across parallel evaluation trajectories under strict prepaid spend caps and hard lifetimes.
