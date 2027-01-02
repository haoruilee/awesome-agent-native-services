# Code Execution Services

> Services that give AI agents a **secure, isolated runtime for executing generated code** — without human-side sandbox setup, without risking the host environment, and with output formatted for direct LLM consumption.

## Why This Category Exists

AI agents that generate and execute code face a fundamental security and logistics problem: where does the code actually run?

Running AI-generated code on the host machine is dangerous — malicious or buggy code can damage the system, exfiltrate data, or consume resources without bound. Building a custom sandbox for each agent is time-consuming and error-prone. Sharing a single sandbox across agents creates isolation failures.

Agent-native code execution services solve this with:

1. **Ephemeral, per-session sandboxes** — each agent run gets a clean isolated environment
2. **Fast startup** — sandboxes ready in ~150ms, not minutes
3. **Stateful execution** — the agent can run multiple code blocks in the same context, with state persisting between calls
4. **Output streaming** — stdout, stderr, charts, and files streamed back to the agent in real time
5. **No infrastructure management** — the agent calls an API; the service handles provisioning and teardown

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [Axern](axern.md) [![⭐](https://img.shields.io/github/stars/cofy-x/axern?style=social)](https://github.com/cofy-x/axern) | Open-source sandbox platform for AI agents | CLI, gRPC/HTTP, Go/Python/TypeScript SDKs, Axrun evidence | ⚠️ |
| [OpenSandbox](opensandbox.md) [![⭐](https://img.shields.io/github/stars/opensandbox-group/OpenSandbox?style=social)](https://github.com/opensandbox-group/OpenSandbox) | Secure, fast, extensible sandbox runtime for AI agents | Sandbox runtime, Kubernetes, MCP server | ✅ |
| [CodeRunner](coderunner.md) [![⭐](https://img.shields.io/github/stars/instavm/coderunner?style=social)](https://github.com/instavm/coderunner) | A local sandbox for your AI agents | Apple Containers, local sandbox CLI, MCP | ✅ |
| [Floo](floo.md) [![⭐](https://img.shields.io/github/stars/getfloo/floo-cli?style=social)](https://github.com/getfloo/floo-cli) | Cloud infrastructure for agents. | Python SDK (`floo-sandbox`), CLI, Agent Skills, REST API, remote MCP (Streamable HTTP) | ✅ |
| [E2B](e2b.md) | Cloud for AI agents — secure sandboxes for AI-generated code | Python SDK, TypeScript SDK, REST API | ❌ |
| [bead](bead.md) | Cloud sandboxes and Linux computers for AI agents | E2B-compatible SDKs, HTTP API, CLI (⚠️ install and enrollment required), hosted and stdio MCP | ✅ |
| [Runloop](runloop.md) | Your AI agent accelerator — Devboxes and agent benchmarks | Python/TS SDK, REST, Runloop CLI (`rli`) + MCP | ✅ |
| [Vercel Sandbox](vercel-sandbox.md) [![⭐](https://img.shields.io/github/stars/vercel/sandbox?style=social)](https://github.com/vercel/sandbox) | Firecracker microVMs for AI-generated and untrusted code | `@vercel/sandbox` SDK, REST API, Sandbox CLI | ❌ |
| [AIO Sandbox](agent-infra-sandbox.md) [![⭐](https://img.shields.io/github/stars/agent-infra/sandbox?style=social)](https://github.com/agent-infra/sandbox) | All-in-one Docker sandbox — browser, shell, VS Code, Jupyter, MCP | Docker image, OpenAPI, Python/JS/Go SDKs, MCP HTTP | ✅ |
| [Agent Sandbox](agent-sandbox.md) | The trusted runtime for untrusted code | REST API, Python SDK, URL onboarding (`skill.md`) | ⚠️ |
| [Riza](riza.md) | AI writes code. Riza runs it. | REST API, Python/TypeScript/Go SDKs, MCP server, self-hosting | ✅ |
| [Agent Sandbox (Kubernetes SIG)](kubernetes-agent-sandbox.md) [![⭐](https://img.shields.io/github/stars/kubernetes-sigs/agent-sandbox?style=social)](https://github.com/kubernetes-sigs/agent-sandbox) | Secure isolated execution layer for autonomous agents on Kubernetes | Sandbox CRD, WarmPool/Claim, Python/Go SDKs, RuntimeClass | ⚠️ |
| [Clawk](clawk.md) [![⭐](https://img.shields.io/github/stars/clawkwork/clawk?style=social)](https://github.com/clawkwork/clawk) | Give a coding agent its own disposable Linux machine, not yours | Local hypervisor VM, DNS-aware egress allow-list, JSON CLI | ⚠️ |
| [Dormice](dormice.md) [![⭐](https://img.shields.io/github/stars/BitMiracle-AI/Dormice?style=social)](https://github.com/BitMiracle-AI/Dormice) | The SQLite of agent sandboxes — self-hosted, idle costs nothing | acquireSandbox, HTTP RPC, E2B SDK compat, dor CLI | ⚠️ |
| [CubeSandbox](cubesandbox.md) [![⭐](https://img.shields.io/github/stars/TencentCloud/CubeSandbox?style=social)](https://github.com/TencentCloud/CubeSandbox) | Instant, Concurrent, Secure & Lightweight Sandbox Service for AI Agents | E2B-compat REST, cubemastercli, CubeCoW, credential vault | ⚠️ |
| [forkd](forkd.md) [![⭐](https://img.shields.io/github/stars/deeplethe/sandstorm?style=social)](https://github.com/deeplethe/sandstorm) | One machine, thousands of sandboxes. | Sandstorm v0.6, gVisor default, Firecracker optional | ✅ |
| [SmolVM](smolvm.md) [![⭐](https://img.shields.io/github/stars/CelestoAI/celesto?style=social)](https://github.com/CelestoAI/celesto) | SmolVM: secure microVM sandboxes for AI agents | Python SDK, smolvm CLI, browser sandbox, snapshots | ⚠️ |
| [Latchkey](latchkey.md) | CI your coding agents can run, read and fix | MCP (Streamable HTTP), REST Jobs API (OpenAPI 3.1), CLI, agent.txt | ✅ |
| [The Vibe Hosting](the-vibe-hosting.md) | One prompt → root Linux → your project is live. | REST API, SSH, URL onboarding (`SKILL.md`), Agent Skill (`npx skills add`) | ⚠️ |
| [briq](briq.md) | Cloud sandboxes for your agents | MCP (Streamable HTTP, OAuth), REST API (OpenAPI 3.1), TypeScript SDK, Python client, CLI, Agent Skill | ✅ |
| [Buddy Sandboxes](buddy-sandboxes.md) | Persistent Linux VMs for AI-generated code and agents | MCP (OAuth or token), TypeScript SDK, REST API, `bdy` CLI, in-sandbox `this` command, Agent Skill | ✅ |
| [ParallelPreview](parallelpreview.md) | A row of versions to use. | MCP (Streamable HTTP, OAuth), MIT stdio adapter, REST API, browser log SDK, Agent Skill | ✅ |
| [Sandboxer](sandboxer.md) | The agent swarm platform | MCP (Streamable HTTP, OAuth or API key), stdio adapter, REST API (OpenAPI), TypeScript/Python SDKs, `sbx` CLI | ✅ |
| [SandBase Sandbox](sandbase-sandbox.md) | A dedicated sandbox for every agent run. | E2B SDK 2.51.0, Sandbox API, Console | ⚠️ |
| [boxfork](boxfork.md) [![⭐](https://img.shields.io/github/stars/mvplab-ai/boxfork?style=social)](https://github.com/mvplab-ai/boxfork) | A sandbox for each agent. Fork it like a file. | Self-hosted daemon (gVisor), HTTP API, Python/TypeScript SDKs, `boxfork mcp` (stdio), CLI | ✅ |
| [kosa8](kosa8.md) | Zero Trust cybersecurity infrastructure for AI agents | MCP (Streamable HTTP, OAuth or API key), REST API (OpenAPI), Python/TypeScript/Go/Ruby/Java SDKs, CLI, keyless trial, URL onboarding (`AGENTS.md`), Agent Skill | ✅ |
| [Heaven](heaven.md) | Fast, reliable, and cheap sandboxes for agents. | MCP (Streamable HTTP, OAuth or project key), HTTP API (OpenAPI 3.1), TypeScript/Python/Ruby/Go/Java SDKs, `hvn` CLI, Agent Skill | ✅ |
| [DeltaBox Lite](deltabox-lite.md) [![⭐](https://img.shields.io/github/stars/delta-box/deltabox-lite?style=social)](https://github.com/delta-box/deltabox-lite) | Lightweight, agent-native sandboxing with diff · commit · abort | `deltabox` CLI, Native Node API, JSON-RPC over stdio, native Landlock/Seatbelt/WinFsp CB-CoW, Pi & DSH plugins | ⚠️ |
| [Harmonic Aristotle](aristotle.md) [![⭐](https://img.shields.io/github/stars/harmonic-ai/aristotle?style=social)](https://github.com/harmonic-ai/aristotle) | Aristotle: AI that formally verifies your code | Hosted Streamable HTTP MCP (`aristotle.harmonic.fun/mcp`, OAuth), `aristotle` CLI, async `aristotlelib` Python SDK, `aristotle.toml` CI, `llms.txt` | ✅ |
| [Kimina Lean Server](kimina-lean-server.md) [![⭐](https://img.shields.io/github/stars/project-numina/kimina-lean-server?style=social)](https://github.com/project-numina/kimina-lean-server) | Check Lean 4 code at scale | Self-hosted FastAPI + pooled Lean 4 REPL server, LRU Mathlib import cache, Docker, `kimina-client` Python SDK | ⚠️ |
| [LumiCage](lumicage.md) | Sandboxes for AI agents, compatible with E2B's SDKs | E2B-compatible REST & SDKs (`E2B_DOMAIN=lumicage.dev`), hosted Streamable HTTP MCP, `@computesdk/lumicage`, persistent volumes, snapshots/forks, egress secret injection | ✅ |
| [Platinum](platinum.md) [![⭐](https://img.shields.io/github/stars/kortix-ai/platinum?style=social)](https://github.com/kortix-ai/platinum) | The full-stack agent cloud. | Bare-metal Cloud Hypervisor microVMs, memory-preserving stop/start, `?resume=true`, disk snapshots/forks, egress-proxy secrets, REST/SDKs/`pt` CLI, OAuth 2.1 remote MCP | ✅ |
| [BlazeBox](blazebox.md) | Fast, isolated computers for your AI agents. | OpenSandbox-compatible REST API, OpenSandbox SDKs (Python, TypeScript, Java/Kotlin, C#, Go), `osb` CLI, `llms.txt` | ⚠️ |
| [Cubicle](cubicle.md) | The cheapest VM sandboxes for AI agents. | HTTP API (OpenAPI 3.1), TypeScript SDK (`@cubicle-hq/sdk`), CLI, `llms.txt` | ⚠️ |
| [ChronoVM](chronovm.md) [![⭐](https://img.shields.io/github/stars/apenugon/chronovm?style=social)](https://github.com/apenugon/chronovm) | The Fastest Linux MicroVM Cloud for Parallel Agent Swarms | Bare-metal Linux 6.12 KVM microVMs, live Merkle CoW forks, 3-way swarm merge, `$0/hr` HITL freeze, hosted & stdio MCP, OpenAPI 3.1, Python/TS SDKs, Agent Skills | ✅ |
| [Agent37 Cloud](agent37.md) | The Cheapest Sandbox for Agents. | REST API, Python and TypeScript clients, CLI, Agent Skill | ⚠️ |
| [KookaBox](kookabox.md) | Box the chaos. Free the agent. | MCP (Streamable HTTP, OAuth or API key), HTTP API (OpenAPI), TypeScript/Python SDKs, CLI, `llms.txt` | ✅ |


---

## Criteria Reminder

To qualify for this category, a service must:

1. Provide **isolated execution environments** — not shared compute.
2. Support **agent-controlled sandbox lifecycle** — create, execute, destroy via API.
3. Return **structured, LLM-ready output** — not raw process output for a human terminal.
4. Support **stateful execution** — multiple code blocks in the same context.
5. Start **fast enough for interactive agent use** — under 1 second cold start.
