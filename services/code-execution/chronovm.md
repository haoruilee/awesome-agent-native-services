# ChronoVM

> **"The Fastest Linux MicroVM Cloud for Parallel Agent Swarms"**

| | |
|---|---|
| **Website** | https://chronovm.com |
| **Docs** | https://chronovm.com/llms.txt · https://chronovm.com/llms-full.txt · https://chronovm.com/openapi.json |
| **GitHub** | https://github.com/apenugon/chronovm |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/apenugon/chronovm?style=social)](https://github.com/apenugon/chronovm) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Disclosure** | Proposed in [issue #655](https://github.com/haoruilee/awesome-agent-native-services/issues/655) by `@apenugon` (founder / team self-submission) |
| **Latest-month signal** | Checked 2026-12-31: [homepage](https://chronovm.com), [llms.txt](https://chronovm.com/llms.txt), [MCP server card](https://chronovm.com/.well-known/mcp.json), [A2A agent card](https://chronovm.com/.well-known/agent-card.json), and [OpenAPI 3.1 spec](https://chronovm.com/openapi.json) returned HTTP 200. Hosted Streamable HTTP MCP `initialize` and `tools/list` on `https://chronovm.com/mcp` returned 16 tools (including `vm_fork`, `vm_exec`, `mint_agent_trial_key`, and playground tools); `POST /edge/playground/run` with `{"demo":"wasm_erp"}` returned HTTP 200 (`ok: true`) |
| **Verified at** | 2026-12-31 |

---

## Official Website

https://chronovm.com

Machine-readable discovery: https://chronovm.com/llms.txt · https://chronovm.com/.well-known/mcp.json · https://chronovm.com/.well-known/agent-card.json · https://chronovm.com/.well-known/ard.json

---

## Official Repo

https://github.com/apenugon/chronovm (MIT-licensed Python & TypeScript SDKs, `chronovm-mcp` stdio bridge, Agent Skills, 23 swarm cookbooks, and framework adapters; the managed cloud hypervisor / control plane is hosted at `https://chronovm.com`)

---

## How to Use (Agent Onboarding)

**Setup prerequisite:** ⚠️ Full persistent accounts (`$5` free starter credit, 2 concurrent 4-vCPU sandboxes, or paid Builder/Pro plans) require a human to sign in once via GitHub OAuth at https://chronovm.com/studio?tab=billing&mode=register to create an API key. For immediate agent self-testing without a browser, agents can call the read-only playground (`POST https://chronovm.com/edge/playground/run`) or mint a rate-limited 24-hour trial key (`$0.25` credit, 1 concurrent 2-vCPU VM, 1/IP/24h) via `POST https://chronovm.com/edge/v1/agent/trial` or the zero-auth MCP tool `mint_agent_trial_key`.

**Interaction pattern:** Hosted Streamable HTTP MCP (`https://chronovm.com/mcp`), stdio MCP (`npx -y chronovm-mcp`), Agent Skills (`npx skills add apenugon/chronovm`), Python & TypeScript SDKs, and REST API (OpenAPI 3.1).

```bash
# 1. Hosted Streamable HTTP MCP (Claude Code):
claude mcp add --transport http chronovm https://chronovm.com/mcp

# 2. Or stdio MCP bridge:
npx -y chronovm-mcp

# 3. Install MIT Agent Skills:
npx skills add apenugon/chronovm

# 4. SDKs (PyPI & npm):
pip install chronovm
npm install chronovm

# 5. Zero-signup read-only live benchmark / playground:
curl -sS -X POST https://chronovm.com/edge/playground/run \
  -H "Content-Type: application/json" \
  -d '{"demo":"swarm_merge"}'
```

Machine-readable reference: https://chronovm.com/llms.txt · https://chronovm.com/openapi.json

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add apenugon/chronovm
```

| Skill | What It Teaches the Agent |
|---|---|
| `chronovm-swarm` | Fanning out parallel Linux 6.12 KVM microVMs via Merkle CoW forks, live vCPU/RAM scaling, 3-way workspace merges, and `$0/hr` HITL freeze/resume |
| `chronovm-browser-swarm` | Running isolated parallel headless browser microVMs with per-branch checkpoints and safe workspace teardown |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Endpoint** | `https://chronovm.com/mcp` |
| **MCP Repo / Package** | https://github.com/apenugon/chronovm (`npx -y chronovm-mcp`) |
| **Server Card** | https://chronovm.com/.well-known/mcp.json |
| **Transport** | Hosted Streamable HTTP and stdio (`chronovm-mcp`) |
| **Authentication** | Zero-auth for discovery and 5 read-only/trial tools (`mint_agent_trial_key`, `playground_swarm_merge`, `playground_wasm_erp`, `agent_swarm_cost_calculator`, `get_pricing_and_pro_upgrade`); Bearer `CHRONOVM_API_KEY` for sandbox lifecycle tools (`vm_fork`, `vm_exec`, `vm_merge`, `vm_sleep`, `vm_wake`, etc.) |
| **Compatible Clients** | Claude Code, Cursor, Claude Desktop, OpenAI Codex CLI, and any Streamable HTTP or stdio MCP client |

---

## What It Does

ChronoVM is a bare-metal Linux 6.12 KVM microVM cloud built specifically for parallel AI agent swarms. Instead of cold-booting fresh containers per agent step, ChronoVM maintains live Merkle copy-on-write (CoW) memory and disk checkpoints so an orchestrator agent can fork running microVMs in milliseconds, burst individual sandboxes up to 32 vCPUs on bare-metal AMD Zen 5 hardware, and reconcile parallel branch edits with a 3-way Merkle filesystem merge.

Between LLM turns or during human-in-the-loop approval pauses, sandboxes freeze full RAM and disk state to a Merkle checkpoint at `$0.00/hr` compute cost (`sleep`/`wake` and `ChronoGate` policy freezes) and resume without losing running process state. ChronoVM exposes its full control plane over OpenAPI 3.1 REST, hosted Streamable HTTP MCP, stdio MCP, A2A agent card discovery, and typed Python and TypeScript SDKs.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "The fastest Linux microVM cloud for parallel agent swarms: fork live Linux 6.12 KVM microVMs in ~2 ms, burst 1 vCPU sandboxes up to 32 vCPU on 96 physical AMD EPYC 9R45 Turin (Zen 5) cores, 3-way merge parallel agent workspaces in ~50 ms, and freeze for human approval at $0/hr." — [llms.txt](https://chronovm.com/llms.txt) |
| **Agent-specific primitive** | Live Merkle CoW microVM forks (`vm_fork`), 3-way parallel agent-swarm workspace merges (`vm_merge`), `$0/hr` ChronoGate HITL freeze/resume (`sleep`/`wake`), idempotent exec outbox, and Tier-0 Wasm dispatch |
| **Autonomy-compatible control plane** | Agents programmatically create, fork, execute commands in, dynamically resize (`scale`), sleep/wake, merge, and destroy microVMs via REST, MCP, or SDKs, with zero-browser read-only playground and rate-limited `$0.25` 24h trial key minting |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://chronovm.com/mcp`, 16 tools / 7 prompts / 39 resources), stdio MCP (`chronovm-mcp`), OpenAPI 3.1 (`https://chronovm.com/openapi.json`), A2A card (`/.well-known/agent-card.json`), ARD (`/.well-known/ard.json`), `llms.txt`, MIT Agent Skills, and Python/TypeScript SDKs |
| **Identity / delegation** | Per-tenant isolated VMM daemons (`user_ns`/`mount_ns`/`pid_ns` + Seccomp + KVM EPT), PostgreSQL 16 `FORCE RLS`, per-tenant AES-256-GCM secret encryption, RBAC roles (`owner`/`admin`/`developer`/`viewer`), spend-capped worker proxy tokens, and verifiable signed execution receipts. Honest boundary: persistent `$5` starter and paid accounts require human GitHub OAuth sign-in once |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Live Merkle CoW Fork** | Fork a running Linux 6.12 KVM microVM (RAM + `/workspace` disk) in milliseconds so parallel agent branches start from identical warm state |
| **3-Way Swarm Merge** | Reconcile parallel branch workspace modifications via host-side Merkle diff without git merge ceremony |
| **ChronoGate HITL Freeze** | Freeze full VM RAM and disk at `$0.00/hr` compute while waiting on a human approval gate, then wake seamlessly |
| **Live Zero-Reboot Scaling** | Dynamically scale vCPUs, RAM (via virtio-balloon), and network bandwidth on a running sandbox without restarting processes |
| **Idempotent Action Outbox & Signed Receipts** | Deduplicate retried agent tool executions and emit verifiable signed execution receipts for auditability |
| **Tier-0 ChronoWasm Dispatch** | Sub-millisecond isolated Wasm execution for lightweight deterministic tool calls alongside full KVM microVMs |

---

## Autonomy Model

1. A human operator signs in once at `https://chronovm.com/studio?tab=billing&mode=register` to provision an API key (or an agent self-tests using the zero-auth playground or a rate-limited 24h `$0.25` trial key via `POST /edge/v1/agent/trial` / MCP `mint_agent_trial_key`).
2. The orchestrator agent connects via hosted MCP (`https://chronovm.com/mcp`), `pip install chronovm`, or `npm install chronovm` and creates or forks isolated Linux 6.12 KVM microVMs.
3. Parallel worker agents execute commands, run tests, browse, or evaluate trajectories concurrently inside hardware-isolated microVMs, scaling vCPUs/RAM on demand.
4. When a policy boundary or human approval is required, ChronoGate freezes the sandbox at `$0.00/hr`; once approved, the agent wakes the VM, runs a 3-way Merkle merge of winning branch outputs, and destroys ephemeral sandboxes.

---

## Identity and Delegation Model

- **Tenant & daemon isolation:** Each tenant runs behind a dedicated isolated VMM daemon (`user_ns`, `mount_ns`, `pid_ns`, Seccomp BPF, KVM EPT) with PostgreSQL 16 `FORCE RLS` across control-plane tables.
- **Role-based access & spend caps:** Organizations enforce `owner`/`admin`/`developer`/`viewer` RBAC roles, per-org budgets, and spend-capped LLM proxy tokens for subagents.
- **Secret isolation:** Secrets are encrypted at rest with per-tenant AES-256-GCM DEKs; raw plaintext tokens are never stored.
- **Auditability:** Execution receipts and idempotent outbox records provide a verifiable trail for agent actions.
- **Honest onboarding boundary:** Persistent accounts (`$5` free starter credit, Builder `$29/mo`, Pro `$149/mo`) require human GitHub OAuth sign-in once; autonomous trial keys are strictly capped (`$0.25` credit, 24h TTL, 1 concurrent 2-vCPU VM, 1/IP/24h).

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Hosted MCP** | Streamable HTTP at `https://chronovm.com/mcp` (16 tools, 7 prompts, 39 resources; discovery at `/.well-known/mcp.json`) |
| **Stdio MCP** | `npx -y chronovm-mcp` (MIT, npm & Official MCP Registry) |
| **REST API** | OpenAPI 3.1 (`https://chronovm.com/openapi.json`, 78 paths) |
| **Python SDK** | `pip install chronovm` (+ `langchain-chronovm`, `llama-index-tools-chronovm`, `crewai-chronovm`, `smolagents-chronovm`) |
| **TypeScript SDK** | `npm install chronovm` (+ `mastra-chronovm`, `ai-sdk-chronovm`, `openai-agents-chronovm`, `langchain-chronovm`, `claude-agent-chronovm`, `llamaindex-chronovm`, `sandcastle-chronovm`, `n8n-nodes-chronovm`) |
| **Agent Discovery** | `https://chronovm.com/llms.txt`, `/.well-known/agent-card.json` (A2A), `/.well-known/ard.json` (ARD), `npx skills add apenugon/chronovm` |

---

## Human-in-the-Loop Support

ChronoVM treats human-in-the-loop approval as a first-class runtime primitive via **ChronoGate**: when an agent encounters a gated action or policy boundary, the microVM's full RAM and disk state freeze to a Merkle checkpoint at `$0.00/hr` compute until an operator approves or rejects the action, after which execution resumes in place without re-running prior steps.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Generic cloud VMs (EC2 / GCE)** | Provision in tens of seconds for long-lived human servers; lack millisecond live Merkle CoW microVM forks, 3-way parallel swarm workspace merges, `$0/hr` HITL policy freezes, and native MCP/A2A agent endpoints |
| **Plain Docker containers** | Share the host Linux kernel rather than hardware KVM microVM isolation, cannot live-fork running memory+disk state across parallel agent branches, and provide no built-in HITL freeze or signed agent execution receipts |

---

## Use Cases

- **Parallel coding & refactor swarms** — fork one warm repository microVM into N isolated branches, run tests in parallel with 32-vCPU burst, and 3-way merge the winning patch.
- **RLVR rollouts & agent evaluations** — snapshot a prepared environment once and fork deterministic isolated Linux 6.12 microVMs across evaluation or RL trajectories.
- **Human-gated autonomous workflows** — pause full sandbox state at `$0/hr` via ChronoGate while waiting on human approval, then resume in milliseconds.
- **Isolated browser & research swarms** — run concurrent untrusted web/code workloads behind hardware KVM + SSRF egress firewall rules with verifiable receipts.
