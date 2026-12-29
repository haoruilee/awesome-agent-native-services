# LumiCage

> **"Sandboxes for AI agents, compatible with E2B's SDKs: set `E2B_DOMAIN=lumicage.dev` and `E2B_API_KEY` to a LumiCage key; the code stays the same."**

| | |
|---|---|
| **Website** | https://lumicage.com |
| **Docs** | https://lumicage.com/docs |
| **GitHub** | No public hosted control-plane repository (compatible with open-source [E2B SDKs](https://github.com/e2b-dev/E2B) and [`@computesdk/lumicage`](https://github.com/computesdk/computesdk/tree/main/packages/lumicage) MIT adapter) |
| **Classification** | `agent-native` |
| **Category** | [Code Execution Services](README.md) |
| **Region & Compute** | Single region (`sg1`, Singapore) · CPU-only (no GPU instances) |
| **Disclosure** | Entry proposed and drafted by the operator of LumiCage (LUMI CLOUD PTE. LTD., Singapore); all claims are limited to publicly verifiable pages and live endpoints. |

---

## Official Website

https://lumicage.com

---

## Official Repo

LumiCage's hosted control plane is proprietary and has no public repository. Client integration uses open-source MIT-licensed SDKs and adapters:

- https://github.com/e2b-dev/E2B — Official E2B Python/TypeScript SDKs (set `E2B_DOMAIN=lumicage.dev` and `E2B_API_KEY`)
- https://github.com/computesdk/computesdk/tree/main/packages/lumicage — `@computesdk/lumicage` multi-provider adapter (MIT)

---

## How to Use (Agent Onboarding)

**Interaction pattern:** ⚠️ Human console signup, $1 card verification, and API key creation required (no zero-human self-signup flow yet)

1. A human operator signs up in the [LumiCage console](https://console.lumicage.com), completes $1 card verification ($10 signup credit for 30 days on the Base plan), and creates an account-scoped API key (`e2b_...`).
2. Point the official E2B SDK or connect the hosted remote MCP server:

```bash
# SDK / REST (drop-in E2B SDK compatibility)
export E2B_DOMAIN=lumicage.dev
export E2B_API_KEY=e2b_...
pip install e2b-code-interpreter
# Then call Sandbox.create() as usual — code stays unchanged

# Hosted Remote MCP (Streamable HTTP)
# Endpoint: https://mcp.lumicage.dev/mcp (Authorization: Bearer <LUMICAGE_API_KEY>)
```

Machine-readable docs and live facts: https://lumicage.com/llms.txt · https://lumicage.com/facts.json · https://lumicage.com/benchmarks

---

## Agent Skills

**Status:** ⚠️ Not yet published

Search community skills: `npx clawhub@latest search lumicage`. For faster access in China, use the official ClawHub mirror: set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `--registry https://cn.clawhub-mirror.com` — [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com).

See: https://agentskills.io/specification to contribute one.

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP Endpoint** | https://mcp.lumicage.dev/mcp |
| **MCP Docs** | https://lumicage.com/docs/mcp |
| **Glama Connector** | https://glama.ai/mcp/connectors/com.lumicage/sandbox (`com.lumicage/sandbox`) |
| **Transport** | Hosted Streamable HTTP |
| **Auth** | Bearer token (`e2b_...` account API key in `Authorization: Bearer <key>`) |
| **Compatible Clients** | Claude Code, Cursor, Claude Desktop, and any Streamable HTTP MCP client |

---

## What It Does

LumiCage provides hosted Firecracker microVM sandboxes in Singapore (`sg1`) built specifically for AI agents to run untrusted code, shell commands, code-interpreter sessions, and headless desktop/browser workflows. It implements E2B's REST API and SDK contract (`E2B_DOMAIN=lumicage.dev`) alongside a hosted remote MCP server (`https://mcp.lumicage.dev/mcp`), sub-second create/resume (measured 143 ms create / 145 ms resume in Singapore on [public daily benchmarks](https://lumicage.com/benchmarks)), shared and exclusive persistent volumes, sandbox/volume snapshots and forks, webhooks, and per-host egress allowlists with outbound header secret injection so raw credentials stay outside the untrusted VM.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | *"Sandboxes for AI agents, compatible with E2B's SDKs: set E2B_DOMAIN=lumicage.dev and E2B_API_KEY to a LumiCage key; the code stays the same."* ([llms.txt](https://lumicage.com/llms.txt), [homepage](https://lumicage.com), [docs](https://lumicage.com/docs)) |
| **Agent-specific primitive** | Sub-second Firecracker microVM sandboxes (143 ms create / 145 ms resume) with code-interpreter and desktop templates, pause/resume, shared and exclusive persistent volumes, sandbox/volume snapshots and forks, and egress-proxy outbound header secret injection so untrusted agent code never receives raw API keys ([docs](https://lumicage.com/docs), [benchmarks](https://lumicage.com/benchmarks)) |
| **Autonomy-compatible control plane** | After one-time human account setup, agents autonomously create, execute in, pause/resume, snapshot/fork, and destroy sandboxes via REST API, E2B SDKs, or remote MCP with control-plane-enforced concurrency, vCPU/RAM/disk caps, TTL timeouts, and up to 100 egress rules ([facts.json](https://lumicage.com/facts.json), [docs](https://lumicage.com/docs)) |
| **M2M integration surface** | E2B-compatible REST API (`https://api.lumicage.dev`), Python & TypeScript E2B SDKs, hosted Streamable HTTP MCP (`https://mcp.lumicage.dev/mcp`), `@computesdk/lumicage` npm package, lifecycle webhooks, plus `/llms.txt` and `/facts.json` ([docs/mcp](https://lumicage.com/docs/mcp), [facts.json](https://lumicage.com/facts.json)) |
| **Identity / delegation** | **Honest boundaries:** Authentication uses account-scoped `e2b_...` API keys rather than distinct per-agent identities or user-to-agent OAuth delegation. Outbound secrets can be bound per target host via the Secrets API so credentials are injected outside the VM. Initial signup, $1 card verification, and API key creation require a human in the dashboard; infrastructure is currently single-region (`sg1`, Singapore), CPU-only (no GPUs), with a proprietary hosted control plane behind open-source E2B / ComputeSDK MIT clients. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Sub-second Firecracker microVM** | Hardware-isolated Linux VM per agent task or session (measured 143 ms create / 145 ms resume in Singapore) |
| **Pause / Resume** | Suspend running VM memory and filesystem state and resume on demand |
| **Persistent Volumes** | Exclusive and shared persistent volumes mounted across sandbox runs |
| **Snapshots & Forks** | Capture sandbox or volume state and fork parallel isolated sandboxes from a clean baseline |
| **Egress Allowlists & Secret Injection** | Per-account and per-sandbox outbound domain/CIDR allowlists (up to 100 rules) with proxy-side header secret injection so raw credentials stay outside the VM |
| **Code Interpreter & Desktop Templates** | Prebuilt templates plus custom template builds via the E2B Template SDK/CLI |

---

## Autonomy Model

1. A human operator completes one-time signup, $1 card verification, and API key creation in the LumiCage console (no zero-human self-signup flow yet).
2. The agent (or agent runtime) creates a sandbox via `https://api.lumicage.dev`, the E2B Python/TypeScript SDK (`E2B_DOMAIN=lumicage.dev`), `@computesdk/lumicage`, or hosted MCP (`https://mcp.lumicage.dev/mcp`).
3. The agent executes shell commands or code, transfers files, mounts persistent volumes, or forks a snapshot for parallel attempts within control-plane TTL, concurrency, and egress bounds.
4. When a sandbox calls external APIs, LumiCage's egress proxy injects bound secret headers outside the VM boundary.
5. The agent pauses the sandbox to preserve state or kills it when the task finishes; TTL enforcement reclaims abandoned sandboxes automatically.

---

## Identity and Delegation Model

- **Account-scoped API keys**: Control-plane and MCP calls authenticate with account-scoped `e2b_...` keys; LumiCage does not currently issue distinct per-agent identities or delegated user-to-agent OAuth tokens.
- **Credential isolation at egress**: The Secrets API binds credentials to specific outbound host rules so the egress proxy injects headers outside the untrusted microVM, preventing raw token exfiltration by prompt-injected code.
- **Control-plane guardrails**: Per-plan concurrency, vCPU/RAM/disk limits, per-sandbox TTL timeouts, and up to 100 egress rules are enforced server-side.
- **Scope boundaries**: Human-operated onboarding ($1 card verification in console), single region (`sg1`, Singapore), CPU-only (no GPU instances), and a proprietary hosted control plane paired with open-source E2B / ComputeSDK MIT client libraries.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **REST API** | `https://api.lumicage.dev` (E2B-compatible HTTP control plane; unauthenticated `GET /sandboxes` returns `401`) |
| **Python & TypeScript SDKs** | Official `e2b` and `e2b-code-interpreter` SDKs with `E2B_DOMAIN=lumicage.dev` |
| **Hosted MCP** | Streamable HTTP at `https://mcp.lumicage.dev/mcp` ([MCP docs](https://lumicage.com/docs/mcp)) |
| **Multi-Provider SDK** | `@computesdk/lumicage` on npm (MIT) |
| **Webhooks** | Sandbox lifecycle event webhooks |
| **Machine-Readable Discovery** | `https://lumicage.com/llms.txt`, `https://lumicage.com/facts.json`, `https://lumicage.com/benchmarks` |

---

## Human-in-the-Loop Support

Initial account registration, billing verification ($1 card verification), and API key creation are performed by a human operator in the dashboard. After setup, sandbox operations run autonomously within configured plan limits and egress allowlists; human approval gates, if desired, are enforced by the calling agent harness before invoking sandbox tools.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **AWS EC2 / Generic Cloud VPS** | Built for long-lived human-administered servers with tens-of-seconds boot times; lacks per-tool-call code-interpreter/MCP surfaces, E2B-compatible pause/resume/fork APIs, and egress-proxy secret injection boundaries. |
| **Self-hosted Docker / Container Hosting** | Shares the host kernel unless paired with custom VM isolation, requires manual cluster/lifecycle operations, and provides no drop-in E2B SDK or hosted remote MCP control plane. |

---

## Use Cases

- **APAC coding and data-analysis agents** — Low-latency Singapore (`sg1`) microVM code execution for Python/Node/shell tool calls without changing existing E2B SDK code.
- **Parallel agent rollouts and evaluations** — Fork prepared sandbox snapshots to test multiple patches or prompts concurrently in isolated VMs.
- **Secret-isolated tool execution** — Let untrusted agent code call third-party APIs through per-host egress allowlists while keeping raw API keys outside the VM.
- **Remote MCP sandbox tooling** — Give Claude Code, Cursor, or other MCP clients a hosted sandbox toolset via `https://mcp.lumicage.dev/mcp`.
