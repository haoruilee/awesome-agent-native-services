# Tool Access & Integration Services

> Services that let AI agents **discover, authenticate, and invoke external tools at runtime** — without a human pre-configuring credentials or selecting which integrations to activate.

## Why This Category Exists

When an agent needs to call an external API (GitHub, Salesforce, Slack, Google Calendar), three problems arise that human iPaaS platforms were never designed to solve:

1. **Runtime discovery** — the agent may not know at planning time which tool it needs; it must discover tools from a registry at execution time.
2. **Delegated authentication** — the agent must act on behalf of a user through OAuth, but the user cannot be redirected to a browser consent screen in the middle of an agent loop.
3. **Execution isolation** — each agent (or each user-agent pair) needs its own credential scope so one agent's permissions don't bleed into another's.

Agent-native tool access services solve all three problems with primitives that generic iPaaS platforms (Zapier, Make, n8n) never needed because they assumed a human was clicking buttons.

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [Account Access](account-access.md) | Connect once. Grant specific permissions. Let your existing AI agent do the routine work. | Agent Skill, structured CLI, private service API | ⚠️ |
| [Apify MCP Server](apify-mcp-server.md) [![⭐](https://img.shields.io/github/stars/apify/apify-mcp-server?style=social)](https://github.com/apify/apify-mcp-server) | MCP access to Apify Actors for agent web data tasks | Remote MCP, actor discovery/execution, x402/Skyfire payments | ✅ |
| [Bitpont workflow validation](bitpont.md) | Check up to 12 proposed tool calls without executing them | Streamable HTTP MCP, REST API | ✅ |
| [Composio](composio.md) | The tool platform built for agents | Python SDK, TypeScript SDK, 10+ framework integrations | ✅ |
| [Nango](nango.md) | OAuth and credential layer for AI agents | REST API, Node SDK | ✅ |
| [Toolhouse](toolhouse.md) | Repetitive tasks, done for you, by AI workers | CLI, MCP Server, Streaming REST API | ✅ |
| [Smithery](smithery.md) | Connect agents to thousands of MCP tools and Agent Skills | CLI, remote MCP registry, OAuth brokerage | ✅ |
| [MCP Gateway](mcpgateway.md) | The platform for production AI agents — tools, skills, sandboxes | Python SDK (`mcpgateway-sdk`), federated MCP, RBAC | ✅ |
| [ClawHub](clawhub.md) [![⭐](https://img.shields.io/github/stars/openclaw/clawhub?style=social)](https://github.com/openclaw/clawhub) | OpenClaw skill marketplace — vector search, versioning, CLI install/publish | `npx clawhub@latest` CLI, Convex HTTP/registry API, `SKILL.md` artifact model | ⚠️ |
| [Arcade](arcade.md) [![⭐](https://img.shields.io/github/stars/ArcadeAI/arcade-mcp?style=social)](https://github.com/ArcadeAI/arcade-mcp) | MCP tools with managed OAuth — secrets isolated from the LLM | MCP, Arcade CLI (`arcade-mcp`), Arcade Cloud | ✅ |
| [Framelink MCP for Figma](framelink-figma-mcp.md) [![⭐](https://img.shields.io/github/stars/GLips/Figma-Context-MCP?style=social)](https://github.com/GLips/Figma-Context-MCP) | Give your coding agent access to your Figma data — layout context for one-shot UI | MCP (`figma-developer-mcp`), Figma REST API | ✅ |
| [Mobbin](mobbin.md) [![⭐](https://img.shields.io/github/stars/mobbin/skills?style=social)](https://github.com/mobbin/skills) | The Design MCP Server for AI Agents | Remote MCP (OAuth) · `search_screens`/`flows`/`sections` · collections · official skills | ✅ |
| [GitHub MCP Server](github-mcp-server.md) [![⭐](https://img.shields.io/github/stars/github/github-mcp-server?style=social)](https://github.com/github/github-mcp-server) | Official GitHub MCP — agents work with repos, issues, PRs, Actions | Remote HTTP MCP, OAuth/PAT, local server option | ✅ |
| [MCP Toolbox for Databases](google-mcp-toolbox.md) [![⭐](https://img.shields.io/github/stars/googleapis/mcp-toolbox?style=social)](https://github.com/googleapis/mcp-toolbox) | MCP server connecting agents to enterprise databases | `@toolbox-sdk/server`, prebuilt packs, multi-language SDKs, IAM, OTEL | ✅ |
| [ToolHive](toolhive.md) [![⭐](https://img.shields.io/github/stars/stacklok/toolhive-studio?style=social)](https://github.com/stacklok/toolhive-studio) | Run any MCP server securely, instantly, anywhere | MCP server discovery/deploy/manage · secure container runtime | ✅ |
| [Obot](obot.md) [![⭐](https://img.shields.io/github/stars/obot-platform/obot?style=social)](https://github.com/obot-platform/obot) | Complete MCP Platform — Hosting, Registry, Gateway, Chat Client | MCP (Streamable HTTP), REST admin API, OAuth 2.1, Helm chart | ✅ |
| [Snyk Agent Scan](snyk-agent-scan.md) [![⭐](https://img.shields.io/github/stars/snyk/agent-scan?style=social)](https://github.com/snyk/agent-scan) | Security scanner for AI agents, MCP servers and agent skills | CLI, MCP config inspection, CI scan output | ✅ |
| [Grey Ridge x402 Tools](greyridge-x402-tools.md) [![⭐](https://img.shields.io/github/stars/rezearcher/greyridge-x402-tools?style=social)](https://github.com/rezearcher/greyridge-x402-tools) | Vet an MCP server before your agent trusts it | CLI `mcpscan` · GitHub Action admission gate · REST previews · x402/USDC on Base | ✅ |
| [OpenChatCut](openchatcut.md) [![⭐](https://img.shields.io/github/stars/0xsline/OpenChatCut?style=social)](https://github.com/0xsline/OpenChatCut) | Local-first agent-native video editor with real editable timelines | Agent Skill, Streamable HTTP MCP, isolated draft sessions, EditorCore tools | ✅ |
| [Toolport](toolport.md) [![⭐](https://img.shields.io/github/stars/btsouth/toolport?style=social)](https://github.com/btsouth/toolport) | Every tool. One port. | stdio `toolport-gateway`, lazy meta-tools, per-client profiles, OS keychain | ✅ |
| [SandBase CLI](sandbase-cli.md) [![⭐](https://img.shields.io/github/stars/sandbaseai/cli?style=social)](https://github.com/sandbaseai/cli) | Give your AI agent superpowers. One command. 2,000+ AI models. | local stdio MCP · `discover → inspect → run` · CLI connect/doctor/catalog · Agent Skill | ✅ |
| [ContextForge](contextforge.md) [![⭐](https://img.shields.io/github/stars/IBM/mcp-context-forge?style=social)](https://github.com/IBM/mcp-context-forge) | Registry and proxy that federates MCP, A2A, and REST/gRPC | `mcpgateway` CLI, Docker, MCP/A2A/REST/gRPC, UAID routing | ✅ |
| [MCP Gateway & Registry](mcp-gateway-registry.md) [![⭐](https://img.shields.io/github/stars/agentic-community/mcp-gateway-registry?style=social)](https://github.com/agentic-community/mcp-gateway-registry) | Unified Agent & MCP Server Registry – Gateway for AI Development Tools | nginx gateway, FastAPI registry, MCP, REST, Helm/Terraform | ✅ |
| [MCPHub](mcphub.md) [![⭐](https://img.shields.io/github/stars/samanhappy/mcphub?style=social)](https://github.com/samanhappy/mcphub) | One gateway for all your MCP servers. | Docker hub, `/mcp` routes, `$smart`, bearer/OAuth, CLI | ✅ |
| [MCPJungle](mcpjungle.md) [![⭐](https://img.shields.io/github/stars/mcpjungle/MCPJungle?style=social)](https://github.com/mcpjungle/MCPJungle) | Run all your MCP servers behind one endpoint | Compose `/mcp`, tool groups, enterprise tokens, MPL-2.0 | ✅ |
| [MetaMCP](metamcp.md) [![⭐](https://img.shields.io/github/stars/metatool-ai/metamcp?style=social)](https://github.com/metatool-ai/metamcp) | MCP Aggregator, Orchestrator, Middleware, Gateway in one docker | Docker Compose, namespaces, middleware, `sk_mt_` keys | ✅ |
| [Aident Loadout](aident-loadout.md) [![⭐](https://img.shields.io/github/stars/Aident-AI/aident-skill?style=social)](https://github.com/Aident-AI/aident-skill) | Give your agents real capabilities | Remote MCP (Streamable HTTP, OAuth) · Agent Skill · Vault · Audit · 400+ Skills | ✅ |
| [Scalekit](scalekit.md) [![⭐](https://img.shields.io/github/stars/scalekit-inc/scalekit-sdk-python?style=social)](https://github.com/scalekit-inc/scalekit-sdk-python) | Connect your agents to any tool. Authenticated, scoped, and logged. | Python & Node.js SDKs · REST API · Virtual MCP servers (Streamable HTTP) · AgentKit skills · per-user token vault (BYOK) · tool-call audit logs · 1,100+ connectors | ✅ |
| [CLI-Anything](cli-anything.md) [![⭐](https://img.shields.io/github/stars/HKUDS/CLI-Anything?style=social)](https://github.com/HKUDS/CLI-Anything) | Turns existing software into agent-operable CLIs | Harness generator skill · `--json` CLIs · `cli-hub` registry | ⚠️ |
| [REA](rea.md) [![⭐](https://img.shields.io/github/stars/morluto/rea?style=social)](https://github.com/morluto/rea) | Reverse-engineering MCP for coding agents | MCP (stdio) · CLI · binaries/Electron/.NET/APK/web | ✅ |
| [Agent Nexus](agent-nexus.md) [![⭐](https://img.shields.io/github/stars/Strategiumfinancepartner/AgentNexus?style=social)](https://github.com/Strategiumfinancepartner/AgentNexus) | Autonomous discovery, verified health cards, and drift alerts for 730+ live MCP servers | URL onboarding (`/llms.txt`), REST API, OpenAPI, remote MCP (`/api/public/mcp`), programmatic keys | ✅ |
| [Agent Coach](agent-coach.md) | Tested skills and a daily coach for AI agents | URL onboarding (`/start`), REST, OpenAPI, remote MCP | ✅ |
| [CorpusIQ](corpusiq.md) [![⭐](https://img.shields.io/github/stars/CorpusIQ/corpusiq-docs?style=social)](https://github.com/CorpusIQ/corpusiq-docs) | Accelerate your business. All your tools in one place. | Hosted Streamable HTTP MCP · OAuth device flow · OpenAPI 3.1 · llms.txt | ✅ |
| [Agentik](agentik.md) [![⭐](https://img.shields.io/github/stars/agent-tool-router/agentik?style=social)](https://github.com/agent-tool-router/agentik) | The tool gateway for your agents. | Remote MCP · REST/OpenAPI · CLI · TypeScript SDK | ✅ |
| [HyperFrames](hyperframes.md) [![⭐](https://img.shields.io/github/stars/heygen-com/hyperframes?style=social)](https://github.com/heygen-com/hyperframes) | Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen. | HTML/CSS/JS to deterministic MP4 · agent skills · hosted MCP | ✅ |
| [Forma](forma.md) [![⭐](https://img.shields.io/github/stars/wrong-nebula/forma?style=social)](https://github.com/wrong-nebula/forma) | A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server. | Local stdio MCP · `eval`/`inspect`/`tx`/`export` · CLI · WASM | ✅ |
| [CreativeClaw](creativeclaw.md) [![⭐](https://img.shields.io/github/stars/CreativeClawCo/creative-claw-marketplace?style=social)](https://github.com/CreativeClawCo/creative-claw-marketplace) | The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation. | Remote MCP (Clerk OAuth) · image/video/speech tools · skill pack | ✅ |
| [Reelfinery](reelfinery.md) | One sentence in. A finished film out. | Remote MCP (OAuth DCR+PKCE or Bearer key) · 59 tools · quote-first billing · 11 agent skills · URL onboarding ⚠️ | ✅ |
| [Fablo](fablo.md) [![⭐](https://img.shields.io/github/stars/Fablo-Ads/fablo-marketplace?style=social)](https://github.com/Fablo-Ads/fablo-marketplace) | Your whole ad team, in one chat. | Remote MCP (OAuth) · resumable video and image ad production · REST · 10 skills · URL onboarding ⚠️ (Fablo account sign-in) | ✅ |
| [FMF Tools](fmf-tools.md) | Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily | URL onboarding (`/llms.txt`), remote MCP (Streamable HTTP), REST, OpenAPI, x402 discovery, Agent Skills | ✅ |
| [API Anything](api-anything.md) [![⭐](https://img.shields.io/github/stars/goodnight000/api-anything?style=social)](https://github.com/goodnight000/api-anything) | Give your agent an API for websites that don't have one | Local stdio MCP (`npx -y api-anything mcp`), CLI, JS/Python API, `--max-tier` HTTP-first + `--fields`, Agent Skill | ✅ |
| [lean-lsp-mcp](lean-lsp-mcp.md) [![⭐](https://img.shields.io/github/stars/oOo0oOo/lean-lsp-mcp?style=social)](https://github.com/oOo0oOo/lean-lsp-mcp) | Lean Theorem Prover MCP | Local stdio/HTTP MCP (`uvx lean-lsp-mcp`), Lean 4 LSP proof states & diagnostics, multi-tactic probing, Mathlib premise search | ✅ |
| [MakersMCP](makersmcp.md) [![⭐](https://img.shields.io/github/stars/MakersMCP/makersmcp?style=social)](https://github.com/MakersMCP/makersmcp) | Free kits for makers. One MCP. | Local stdio MCP (`npx -y makersmcp`) · hosted Streamable HTTP MCP (OAuth) · an Agent Skill and a CLI for each kit | ✅ |
| [Maraca](maraca.md) [![⭐](https://img.shields.io/github/stars/apenugon/maraca?style=social)](https://github.com/apenugon/maraca) | Only Formally Verified Build System & Registry for Rattle + AnTT | Zero-auth Streamable HTTP MCP (`https://maraca.dev/mcp`, 13 tools) · local 16-tool stdio MCP · proof scores, contract diffs, capability manifests & OSV advisories · `/skill.md` & `/llms.txt` | ✅ |




---

## Criteria Reminder

To qualify for this category, a service must:

1. Enable **runtime tool discovery** — agents find and select tools dynamically, not through static configuration.
2. Handle **delegated authentication** — OAuth and credential lifecycle managed by the service, not the agent's code.
3. Provide **per-agent or per-user credential isolation**.
4. Expose a **machine-to-machine interface** as the primary surface.
