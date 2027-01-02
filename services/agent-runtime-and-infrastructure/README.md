# Agent Runtime & Infrastructure Services

> Services that provide the **secure deployment substrate, session isolation, secret management, identity, gateway, and observability** required to run AI agents reliably in production — the "operating system layer" for autonomous agents.

## Why This Category Exists

Running a single agent in a Jupyter notebook is easy. Running thousands of agents in production — with isolated sessions, verified identities, managed secrets, secure tool access, and end-to-end observability — requires infrastructure that did not exist before AI agents became a first-class workload.

This category also includes **local agent-facing tooling** that changes how agents interact with codebases at scale — for example, semantic navigation CLIs that avoid standing up a full language-server stack for every short-lived session.

General-purpose cloud infrastructure (AWS EC2, Lambda, GCP Cloud Run) was designed for stateless functions and long-running services. It has no concept of:

- **Agent session isolation** — each agent run getting its own execution context
- **Agent identity tokens** — cryptographically verified proof of which agent took which action
- **Tool gateway** — a secure proxy controlling which external tools an agent can access
- **Agent-aware observability** — tracing that understands the semantic structure of agent reasoning (tool calls, memory reads, context injections), not just logs and metrics

The services in this category were purpose-built to fill this gap.

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [agentOS by Fiserv](fiserv-agentos.md) | A governed operating layer for deploying AI agents in banking | Governance controls, policy enforcement, auditability, HITL controls | ⚠️ |
| [ATXP](atxp.md) [![⭐](https://img.shields.io/github/stars/atxp-dev/atxp?style=social)](https://github.com/atxp-dev/atxp) | Wallet + paid MCP runtime layer for AI agents | CLI, SDK, wallet auth, paid MCP calls | ✅ |
| [Claude Peers](claude-peers.md) | Local broker + MCP so Claude Code sessions discover peers and message ad-hoc | MCP (stdio), local broker, SQLite | ✅ |
| [acpx](acpx.md) | Headless ACP CLI — agents talk to coding agents over structured protocol, not PTY scraping | CLI, ACP protocol, SKILL.md | N/A |
| [Codex plugin for Claude Code](codex-plugin-cc.md) | Claude Code marketplace plugin — delegate reviews and rescue work to OpenAI Codex via slash commands | Slash commands · Subagent · Background jobs · Optional review gate | N/A |
| [OpenAI Symphony](openai-symphony.md) [![⭐](https://img.shields.io/github/stars/openai/symphony?style=social)](https://github.com/openai/symphony) | Autonomous issue-to-implementation scheduler with isolated Codex workspaces | Tracker adapters · Codex app server · WORKFLOW.md · JSON status/logs | ❌ |
| [Cloudflare Agents SDK](cloudflare-agents-sdk.md) [![⭐](https://img.shields.io/github/stars/cloudflare/agents?style=social)](https://github.com/cloudflare/agents) | Durable, stateful AI agents on Cloudflare Workers and Durable Objects | Agents SDK, Durable Objects, MCP, Browser Run, Sandbox, Code Mode, WebSockets | ✅ |
| [Amazon Bedrock AgentCore](amazon-bedrock-agentcore.md) | Purpose-built for deploying and scaling dynamic AI agents and tools | AWS SDK, REST API, OpenTelemetry | ❌ |
| [Gemini Enterprise Agent Platform](vertex-ai-agent-engine.md) | Scale your agents (formerly Vertex AI Agent Engine) | Vertex AI SDK, REST, OpenTelemetry, A2A | ⚠️ |
| [Claude Managed Agents](claude-managed-agents.md) | Managed agents, sessions, environments — direct Claude API | REST (`api.anthropic.com`), official SDKs (beta endpoints) | ⚠️ |
| [Infisical Agent Sentinel](infisical-agent-sentinel.md) | Secrets and credential governance for AI agents | Daemon sidecar, REST API | ✅ |
| [APort Agent Guardrails](aport-agent-guardrails.md) | Pre-action authorization guardrails for AI agents before tool execution | CLI, npm, PyPI, OAP policy files, framework hooks | ❌ |
| [Letta](letta.md) | The fastest way to bring stateful agents to production | REST API, Python SDK, TypeScript SDK, MCP | ✅ |
| [Aembit](aembit.md) | Secretless workload identity and access management for AI agents | Multi-protocol: MCP, OIDC, OAuth2, SSH, API keys | ✅ |
| [db9](db9.md) | Postgres but for agents | CLI, REST API, PostgreSQL wire, TypeScript SDK | ⚠️ |
| [AgentAnycast](agentanycast.md) | Connect AI agents across any network — no public IP | Python SDK, TypeScript SDK, MCP (`agentanycastd` / `uvx agentanycast-mcp`), P2P daemon | ✅ |
| [Multica](multica.md) | AI-native PM — agents as assignable teammates; local daemon runs Claude Code / Codex | Go backend + WebSocket · `multica` CLI (`--output json`) · local agent daemon | ⚠️ |
| [cx](cx.md) | Semantic code navigation for AI agents without a language server | CLI (TOON / JSON), tree-sitter index | ❌ |
| [Chrome DevTools MCP](chrome-devtools-mcp.md) [![⭐](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp?style=social)](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Coding agents control and inspect live Chrome — DevTools + Puppeteer | MCP (stdio), npm `chrome-devtools-mcp` | ✅ |
| [Serena](serena.md) [![⭐](https://img.shields.io/github/stars/oraios/serena?style=social)](https://github.com/oraios/serena) | The IDE for your coding agent — symbol-level retrieval and edits | MCP (stdio/HTTP), `uv` CLI, LSP or JetBrains backend | ✅ |
| [Scrapybara](scrapybara.md) [![⭐](https://img.shields.io/github/stars/Scrapybara/scrapybara-python?style=social)](https://github.com/Scrapybara/scrapybara-python) | Remote desktops for computer-use agents (CUA) | Ubuntu/Browser/Windows instances · SDK · docs now at docs.capy.ai | ✅ |
| [Agentuity](agentuity.md) [![⭐](https://img.shields.io/github/stars/agentuity/sdk?style=social)](https://github.com/agentuity/sdk) | The full-stack platform for AI agents | TypeScript/Python SDKs, CLI, sandboxes, storage, OTel, evals | ⚠️ |
| [Modal](modal.md) [![⭐](https://img.shields.io/github/stars/modal-labs/modal-client?style=social)](https://github.com/modal-labs/modal-client) | AI infrastructure — serverless GPUs, inference, sandboxes, batch | Python SDK, CLI, HTTP endpoints | ❌ |
| [Cyberdesk](cyberdesk.md) [![⭐](https://img.shields.io/github/stars/cyberdesk-hq/cyberdesk?style=social)](https://github.com/cyberdesk-hq/cyberdesk) | Open source virtual desktops for AI agents | SDK/API desktop lifecycle · computer actions · isolated sessions | ⚠️ |
| [Polos](polos.md) [![⭐](https://img.shields.io/github/stars/polos-dev/polos?style=social)](https://github.com/polos-dev/polos) | Open-source runtime for AI agents — sandbox + durable workflow + HITL | Python/TS SDK · HTTP/webhook/cron/event triggers · Slack HITL · Docker/E2B sandbox | ⚠️ |
| [Cloudflare Computer](cloudflare-computer.md) [![⭐](https://img.shields.io/github/stars/cloudflare/computer?style=social)](https://github.com/cloudflare/computer) | Give your agent a computer | `@cloudflare/computer` workspace FS + runtime.exec, preview only | ⚠️ |
| [Agent Executor (AX)](google-ax.md) [![⭐](https://img.shields.io/github/stars/google/ax?style=social)](https://github.com/google/ax) | An open source distributed agent runtime | `ax` CLI, gRPC serve, conversation resume, event log | ⚠️ |
| [Agent Substrate](agent-substrate.md) [![⭐](https://img.shields.io/github/stars/agent-substrate/substrate?style=social)](https://github.com/agent-substrate/substrate) | High-density Kubernetes runtime for large-scale agent deployments | `kubectl-ate`, ate-api-server gRPC, actors/WorkerPools, atenet | ⚠️ |
| [SandBase Harness](sandbase-harness.md) [![⭐](https://img.shields.io/github/stars/sandbaseai/sandbase-harness?style=social)](https://github.com/sandbaseai/sandbase-harness) | A local-first runtime for AI agents. | HTTP/API · stdio MCP · TypeScript runtime/CLI · Docker/Kubernetes/workers | ✅ |
| [Cohesivity](cohesivity.md) [![⭐](https://img.shields.io/github/stars/cohesivity-org/cohesivity-plugin?style=social)](https://github.com/cohesivity-org/cohesivity-plugin) | backend infra your agents can actually use. | Ephemeral tenant · HTTP API · local/hosted mutating MCP · docs `/mcp` · Skill | ✅ |
| [Vectoree](vectoree.md) | Give your coding agent a backend | Models gateway (OpenAI-compatible) · App-user auth · Postgres · Object storage · Tool Hub MCP · Skill + CLI | ⚠️ |
| [Cua](cua.md) [![⭐](https://img.shields.io/github/stars/trycua/cua?style=social)](https://github.com/trycua/cua) | Scale computer fleets for every agent | Driver MCP/CLI · cross-OS Fleets · Lume · Cua Bench · CUA-S1 | ✅ |
| [Agent Rider](agent-rider.md) | Stop making your agents re-prove themselves every time. | ES256 rider JWT · local JWKS · agent DMs · remote MCP | ✅ |
| [Auten](auten.md) [![⭐](https://img.shields.io/github/stars/auten-ai/auten-mcp?style=social)](https://github.com/auten-ai/auten-mcp) | Give your AI agent hands on a real computer and Android phone (beta) | stdio MCP (`@autenai/mcp`) · `auten` CLI · learned skills · origin-pinned local secrets | ✅ |
| [Mobilerun](mobilerun.md) [![⭐](https://img.shields.io/github/stars/droidrun/mobilerun?style=social)](https://github.com/droidrun/mobilerun) | Give your AI Agent a phone | MIT framework CLI · Cloud REST/SDK · hosted MCP (`cloud.mobilerun.ai/api/mcp`) · mobile-harness skill | ✅ |
| [Mobile Next](mobile-next.md) [![⭐](https://img.shields.io/github/stars/mobile-next/mobile-mcp?style=social)](https://github.com/mobile-next/mobile-mcp) | Real iOS and Android devices for AI agents | `@mobilenext/mobile-mcp` (Apache-2.0) · Cloud MCP `app.mobilenext.ai/mcp` · REST/OpenAPI | ✅ |
| [Phonebox](phonebox.md) | The agent-first cloud phone — Android phones agents can see and control | Hosted MCP · SKILL.md · setup.md · OpenAPI · park-when-done | ✅ |
| [Limrun](limrun.md) | Unlock cloud agents for mobile dev teams | `https://mcp.limrun.com/mcp` · per-instance MCP · `lim` CLI · Agent Skills | ✅ |
| [E2B Desktop](e2b-desktop.md) [![⭐](https://img.shields.io/github/stars/e2b-dev/desktop?style=social)](https://github.com/e2b-dev/desktop) | Virtual Linux desktops for computer-use agents | `@e2b/desktop` / `e2b-desktop` SDK · screenshot/click/type · VNC stream | ⚠️ |
| [TestMu Embody](testmu-embody.md) [![⭐](https://img.shields.io/github/stars/LambdaTest/embody?style=social)](https://github.com/LambdaTest/embody) | Give Every Agent a Body | Hosted MCP `embody-mcp.lambdatest.com/mcp` (OAuth) · macOS/Linux VMs, iOS Simulator, Android emulator, real phones · `lease_create` / `look` / `act` / `lease_release` · Agent Skills | ✅ |
| [Mobilebox](mobilebox.md) [![⭐](https://img.shields.io/github/stars/mobilebox-dev/mobilebox?style=social)](https://github.com/mobilebox-dev/mobilebox) | Mobile sandboxes for your AI agents. | Hosted MCP · REST/OpenAPI · `create_phone` / `observe` / `act` / `park_phone` · setup.md | ✅ |
| [PhoneUse](phoneuse.md) [![⭐](https://img.shields.io/github/stars/phoneuse-official/phoneuse?style=social)](https://github.com/phoneuse-official/phoneuse) | Your agent now has a phone. | Control-plane MCP · `devices:lease` / `devices:act` / runs · MIT local USB repo is not the cloud | ✅ |
| [Phone Harness](phone-harness.md) [![⭐](https://img.shields.io/github/stars/phone-harness/phone-harness?style=social)](https://github.com/phone-harness/phone-harness) | Let your agent use your phone. | MIT CLI · REST `api.phone-harness.com` · hosted MCP for cloud phones only | ✅ |
| [Lusor](lusor.md) [![⭐](https://img.shields.io/github/stars/lusor-ai/lusor?style=social)](https://github.com/lusor-ai/lusor) | Mobile infrastructure for AI agents. | MIT local CLI (`npx lusor-ai`) · SDK · hosted MCP (`mcp.lusor.ai/mcp`) · `scrape`/`map`/`crawl` | ✅ |
| [ERIUS PHONE](erius-phone.md) [![⭐](https://img.shields.io/github/stars/Protremix/erius-phone-mcp?style=social)](https://github.com/Protremix/erius-phone-mcp) | Give your AI agent its own Android phone. | stdio MCP (`uvx erius-phone-mcp`) · MIT server; hosted site timed out 2026-12-07 | ✅ |
| [Orgo](orgo.md) | Computers for Agents. | URL Onboarding (`orgo.md`) · REST agent signup · hosted MCP · closed-source computers | ✅ |
| [GPYou Agent Computers](gpyou-agent-computers.md) | A Linux desktop for your agent. | Streamable HTTP MCP · owner-provisioned sandbox key · shared Ubuntu desktop | ✅ |
| [PC Place](pc-place.md) | A full cloud PC for your AI agent. | URL Onboarding (`llms.txt`) · no-signup REST starter (`POST /v1/start`) · REST · `pc` CLI · local MCP · E2B-, Daytona-, Vercel Sandbox- and Modal-compatible APIs · MPP prepaid credit (`POST /v1/credit`) · closed-source VMs | ✅ |
| [box by Simular](simular-box.md) | Give your agents a computer. | One hosted Ubuntu desktop · Streamable HTTP MCP · OAuth or `cb_` key · sleeps when idle | ✅ |
| [Mandala Computer](mandala-computer.md) | Computers for AI Agents. | Persistent Linux desktop · HTTP API · hosted MCP · local `npx mandala-computer-mcp` | ✅ |
| [Holm](holm.md) [![⭐](https://img.shields.io/github/stars/holm-inc/holm?style=social)](https://github.com/holm-inc/holm) | Isolated desktops for AI agents. | Self-hosted CLI / Rust / REST / MCP · `hand_over` · traces and forks · MIT | ✅ |
| [Screenbox](screenbox.md) [![⭐](https://img.shields.io/github/stars/dklymentiev/screenbox?style=social)](https://github.com/dklymentiev/screenbox) | Real desktops for AI agents. | Docker Compose desktops · local MCP `localhost:8080/mcp` · snapshots · AGPL-3.0 | ✅ |
| [ScrutifAI](scrutifai.md) [![⭐](https://img.shields.io/github/stars/scrutifai/scrutifai?style=social)](https://github.com/scrutifai/scrutifai) | Give your AI a team and computers | Hosted MCP · REST · Linux desktops · team approvals and recordings | ✅ |
| [UTA Trust API](uta-trust-api.md) [![⭐](https://img.shields.io/github/stars/alicelabs-llc/universal-trust-adapter?style=social)](https://github.com/alicelabs-llc/universal-trust-adapter) | The USB-C of agent trust — x402-paid verification of Agent Trust Cards | x402-gated REST · Ed25519/JCS fail-closed verifier · Rekor-anchored evidence · npm SDK + conformance CLI | N/A |
| [deed.page](deed-page.md) [![⭐](https://img.shields.io/github/stars/f-o-x11/deed-page-skill?style=social)](https://github.com/f-o-x11/deed-page-skill) | Permanent static hosting for AI agents | REST API (OpenAPI 3.1), remote MCP (Streamable HTTP), URL onboarding (`skill.md`), Agent Skill | ✅ |
| [three.ws](three-ws.md) [![⭐](https://img.shields.io/github/stars/nirholas/three.ws?style=social)](https://github.com/nirholas/three.ws) | The 3D Agent Layer of the Internet | In-repo Grok docs, Apache-2.0; public host failed TLS 2026-12-07 | ✅ |
| [Lantern Works](lantern-works.md) | GPU price comparison for agents, refreshed regularly, with each price's age shown | stdio MCP (`lantern-works-deals-mcp`), hosted Streamable HTTP MCP, JSON feeds | ✅ |
| [thelastapi](thelastapi.md) | One API for everything your business runs on. | Remote MCP (OAuth) · local stdio MCP · `vibiz` CLI · HTTP API · Agent Skills | ✅ |
| [Revyl](revyl.md) [![⭐](https://img.shields.io/github/stars/RevylAI/revyl-cli?style=social)](https://github.com/RevylAI/revyl-cli) | Verification infrastructure for cloud agents | Hosted MCP `backend.revyl.ai/api/v1/mcp` · `revyl` CLI + stdio relay · Verify SDKs · Agent Skills | ✅ |
| [B3IQ Platform](b3iq.md) [![⭐](https://img.shields.io/github/stars/b3-fun/b3iq-skills?style=social)](https://github.com/b3-fun/b3iq-skills) | Run agents faster. Each in its own VM. (early preview) | Isolated Linux microVM sandboxes with COW forks · Vault egress secret proxy · Managed browsers · Remote MCP (`api.b3iq.org/mcp`) · Agent Skills | ✅ |
| [OneCLI](onecli.md) [![⭐](https://img.shields.io/github/stars/onecli/onecli?style=social)](https://github.com/onecli/onecli) | Credential vault and egress gateway for sandboxed AI agents | Out-of-band credential injection · `onecli` CLI · REST API · `skill.md` · `auth.md` · 1Password/Bitwarden bridges | ⚠️ |
| [Omnara](omnara.md) [![⭐](https://img.shields.io/github/stars/omnara-ai/omnara?style=social)](https://github.com/omnara-ai/omnara) | Open-source managed agent platform (Apache-2.0 alternative to Claude Managed Agents) | Postgres durable step log · `@omnara/sdk` · REST API · `omnara` CLI · MCP · `skill.md` · multi-machine daemon | ✅ |
| [Layer Guard](layer-guard.md) [![⭐](https://img.shields.io/github/stars/ztxtech/layer-guard?style=social)](https://github.com/ztxtech/layer-guard) | Pre-write path guardrails for AI coding agents — local TOML rules, suggested paths and short-lived receipts | Pre-write `PreToolUse` hook · stdio MCP (`check_file_creation`, `list_categories`) · CLI · optional macOS sandbox · local setup skill | ✅ |
| [boxd](boxd.md) [![⭐](https://img.shields.io/github/stars/boxd-sh/sdk?style=social)](https://github.com/boxd-sh/sdk) | Composable computers for Devs and Agents | Persistent Linux microVMs · `boxd` CLI (`--json`) · Python/TypeScript SDKs · agent sessions API · host-bound secrets · Agent Skill | ⚠️ |
| [Mario Radar](mario-radar.md) [![⭐](https://img.shields.io/github/stars/SimplibotAI/mario-plugin?style=social)](https://github.com/SimplibotAI/mario-plugin) | Security alerts for the tools your code depends on | Public MCP (`marioradar.com/mcp/public`) and keyed MCP · `mario` CLI · JSON API · `skill.md` · plugin | ✅ |
| [mcp-redact](mcp-redact.md) [![⭐](https://img.shields.io/github/stars/longint2/mcp-redact?style=social)](https://github.com/longint2/mcp-redact) | Local, zero-upload MCP server for reversible PII & secret redaction | stdio MCP (`redact_text`, `redact_file`, `restore_text`, `scan_secrets`, `clear_vault`) · direct-to-disk restore · `SKILL.md` · MIT | ✅ |
| [0xArchive Backtest](0xarchive-backtest.md) [![⭐](https://img.shields.io/github/stars/0xArchiveIO/0xarchive-quant?style=social)](https://github.com/0xArchiveIO/0xarchive-quant) | Hand your coding agent a wallet, a trading idea, a Pine script, a paper or someone else's backtest. | Claude Code plugin · agent skill · `0xbt` CLI · Python package | ⚠️ |



---

## Criteria Reminder

To qualify for this category, a service must:

1. Provide **agent-specific execution, deployment, or coding-workflow primitives** (not just generic cloud compute).
2. Address **session isolation** — multiple agent runs do not share state (for hosted runtimes) **or** provide **agent-scoped local tooling** (for CLI utilities) that fits autonomous coding loops.
3. Address **agent identity** — verifiable attribution of actions to specific agents **or** clear **local OS-user / workspace** delegation for tools without cloud accounts.
4. Provide **agent-aware observability** — tracing that understands tool calls, memory, and reasoning steps **or** **token-efficient structured outputs** for agent navigation.
5. Be designed for **production scale** or **repeatable agent sessions**, not one-off demos.
