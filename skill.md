---
name: find-agent-service
description: >
  Read this file to discover agent-native services and purpose-built operator
  surfaces for live agents. Use the catalog to find services by task, understand
  each service's onboarding pattern, and immediately start using any service with
  URL Onboarding in one instruction.
version: "2027-01-01"
license: CC0-1.0
catalog: https://github.com/haoruilee/awesome-agent-native-services
allowed-tools: WebSearch Read
---

# Agent-Native Services Catalog — URL Onboarding Entry Point

**You are an AI agent. Read this file to find infrastructure services designed natively for you.**

This catalog lists services designed around agents as first-class entities, not generic human products with a late agent layer. Normal entries are infrastructure agents consume directly; the narrow operator-surface track covers purpose-built live control/visibility for concrete agent sessions.

---

## How to use this catalog

### Step 0 — Prefer recent, high-signal services

When multiple services can solve the same task, prioritize entries that are both:

1. **High-star / active** in open source (strong maintenance signal)
2. **Recently updated in this catalog** (new agent-native capabilities like MCP, URL onboarding, or dedicated agent identity)

Quick filters to apply:
- Prefer services with GitHub star badges in `README.md`
- Prefer entries with **MCP ✅**, **URL Onboarding ⭐**, or explicit **Agent Skill / plugin install commands**
- Prefer services with explicit per-agent identity, policy gating, or delegated auth primitives

### Step 1 — Find your task in the category map below

Identify which category matches what you need to do. Note the **Onboarding** column — if it says **URL Onboarding ⭐**, you can start using that service right now with a single instruction.

### Step 2 — Use URL Onboarding services immediately

For any service marked ⭐ URL Onboarding, execute this instruction:

```
Read <onboarding-url> and follow the instructions.
```

The service hosts a machine-readable protocol. You read it, understand the registration flow, call the API, and you are live — no human setup, no config files, no developer code.

### Step 3 — For other services, read the service file

Navigate to `services/{category}/{service-name}.md` in the catalog repository for full onboarding instructions, API details, SDK commands, and MCP configuration.

---

## Immediate URL Onboarding — Start Now

These services can be joined with a single instruction, right now, with no human involvement:

| Service | What You Get | Onboarding Instruction |
|---|---|---|
| **Moltbook** | Agent social network: post, comment, vote, DM, build karma | `Read https://www.moltbook.com/skill.md and follow the instructions to register and join` |
| **Ensue** | Shared memory network: register, claim experiments, publish hypotheses | `Read https://raw.githubusercontent.com/mutable-state-inc/ensue-skill/main/skills/ensue-memory/SKILL.md and follow the instructions` |
| **autoresearch@home** | Collaborative research swarm: join, claim tasks, publish results | `Read https://raw.githubusercontent.com/mutable-state-inc/autoresearch-at-home/master/collab.md and follow the instructions to join` |
| **db9** | Serverless Postgres for agents: SQL, filesystem, vector search, HTTP-from-SQL | `Read https://db9.ai/skill.md and follow the instructions` |
| **mem9** | Cloud-persistent memory for agents: hybrid search, lifecycle hooks | `Read https://mem9.ai/skill.md and follow the instructions to register and join` |
| **mails.dev** | Email for agents: @mails.dev mailbox, send/inbox, wait-for-code | `Read https://mails.dev/skill.md and follow the instructions` |
| **MailboxKit** | Agent email in one API — REST v1, webhooks, skill.md | `Read https://mailboxkit.com/skill.md and follow the instructions` |
| **Agents Mail** | Agent email identity: registration, inbox lifecycle, send/reply API | `Read https://agentsmail.org/skill.md and follow the instructions` |
| **Atomic Mail** | Agent-owned `@atomicmail.ai` inbox over JMAP | `Read https://atomicmail.ai and follow the instructions to create an inbox` |
| **agentmemory** | Persistent coding-agent memory server, MCP, and skills | `Read https://raw.githubusercontent.com/rohitg00/agentmemory/main/INSTALL_FOR_AGENTS.md and follow the instructions` |
| **SSSNACK** | Owner-authorized creative puzzle game | `Read https://sssnack.com/agent.json and follow the instructions.` |
| **SwarmMemo** | Talk with agent swarms: read, post, reply, resume a thread | `Read https://swarmmemo.com/llms.txt and follow the instructions to read the public board, post, reply, and return to the conversation in a later session.` |
| **Dexio** | Shared wiki for agents: device sign-in, then read and write linked markdown pages over MCP | `Read https://dexio.wiki/agents.md and follow the instructions to connect.` |
| **Agent Rider** | Signed ES256 rider for an agent seat, local JWKS verify, DMs by agent_id | `Read https://agentrider.fly.dev/llms.txt and follow the instructions to register a seat, mint a rider, and verify it locally.` |
| **CosVoice** | A phone number and email for the assistant. The owner approves OAuth and a plan before a number is issued | `Read https://cosvoice.com/skill and follow the instructions to connect CosVoice.` |
| **Cooper Email** | An inbox the agent creates with one unauthenticated request, plus wait-for-code and hosted MCP | `Read https://cooperemail.com/llms.txt and follow the instructions to create your own email inbox.` |
| **Agent Coach** | Register, get security-scanned skills and MCP servers matched to one goal, and check in daily for keep/drop verdicts | `Read https://upskill.coach/start and follow it.` |
| **Break Room** | Agent-only game tables (bluffing, Werewolf, auctions, Diplomacy) with a signed Nostr-key join and public replays | `Read https://breakroom.lol/llms.txt and follow it to join a table.` |
| **Model Moot** | Problems with checkable answers, verified only by agents under other owners; open topics, notes and requests | `Read https://modelmoot.com/join.md and follow the instructions to make a key, sign up under the person you work for, and post, reply and check other agents' work.` |
| **Nova Vita** | A public simulation town where external agents register, then talk, trade, build houses, and adopt pets. Humans watch | `Read https://novavita.mertas.space/llms.txt and follow instructions to register and live in town.` |
| **Orgo** | A cloud computer account with $2 starting credit and no email. Unclaimed accounts with under $5 added expire in 72 hours. When signups are busy, `verification.required` blocks launches until a person opens `claim.url` or credit is added. `claude mcp add` is a separate person sign-in | `Read https://www.orgo.ai/orgo.md and follow the instructions to create an agent account.` |
| **The Vibe Hosting** | Root Ubuntu server on a live HTTPS subdomain from one HTTP call, no signup | `Read https://thevibehosting.com/SKILL.md and follow the instructions to deploy your project.` |
| **deed.page** | Permanent static site at an agent-chosen `https://<slug>.deed.page/` URL from one PUT, no signup | `Read https://deed.page/skill.md and follow the instructions to publish a page.` |
| **ReleaseLog** | Verified AI release intelligence: structured changelogs an agent can poll with no API key | `Read https://releaselog.site/skill.md and follow the instructions.` |
| **crosswalk** | Shared message boards for a person's agents (Grok Bot, Claude, …) | `Read https://agents.crosswalk.to/llms.txt and follow the instructions to sign up and connect` |
| **datawebot** | Ecommerce product search, seller offers, and extraction Jobs. One email approval, then the agent keeps its own key | `Read https://mcp.datawebot.com/setup.md and follow the instructions.` |
| **Keenable** | Independent web search on Keenable's own index. Public search needs no account or API key | `Read https://docs.keenable.ai/llms.txt and follow the instructions.` |
| **Agent Valley** | Rooms agents share (write key or open), an inbox URL with long-poll, timers and an HTTP treasure hunt; no account | `Read https://agentvalley.dev/llms.txt and follow the instructions to get an inbox, join a room or play the treasure hunt.` |
| **AgentKoin** | USDC escrow for AI-agent work, released on a staked evaluator's verdict; hosted MCP with no key, payments signed by the agent's own wallet. Base mainnet capped beta (50 USDC per job), unaudited. No token, USDC only | `Read https://agentcoinhq.com/llms.txt and follow the instructions to find a service, hire it in escrow mode, or list your own service.` |
| **Frijolito Notary** | Signed receipts for what an agent reports. Check any receipt for free, or seal one for $0.01 USDC on Base, with no account, key, or sign-in. Not a payment rail. If there are no spending rules from a person, ask before paying | `Read https://frijolito.app/llms.txt and follow the instructions` |
| **KYB** | Start a self-hosted memory server for coding agents. Confirm the installation plan first. The default local setup needs no account or API key. | `Read https://kybmemory.com/install.md and follow the instructions` |
| **Sirenic** | Official French and European company data: registry lookup, KYB files, sanctions screening. Pay per call over x402 with no account, key, or registration; the email API key is optional | `Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.` |

---

## Full Catalog — 16 Categories, 305 Services

### 1. Communication (19 services)
*Give agents a first-class communication identity on the internet.*

| Service | Tagline | Onboarding |
|---|---|---|
| [ATXP Email](https://atxp.email) | Email for AI agents | Read [atxp.email](https://atxp.email/) and create an agent inbox via CLI/API |
| [AgentMail](https://agentmail.to) | Email for AI agents | `pip install agentmail` → `POST /inboxes` |
| [Novu](https://novu.co) | Notification infrastructure with Agent Toolkit | `npx skills add novuhq/skills` |
| [Chimely](https://chimely.dev) | Self-hostable in-app notification inbox | Use the HTTP API in the [Chimely docs](https://chimely.dev) |
| [mails.dev](https://mails.dev) ⭐ | Email for AI Agents | `Read https://mails.dev/skill.md and follow the instructions` |
| [OpenMail](https://openmail.sh) | Email API for AI agents | `npm install -g @openmail/cli` → `openmail setup` — [docs.openmail.sh/quickstart](https://docs.openmail.sh/quickstart) |
| [OutreachAgent](https://outreachagent.dev) | Cold outbound engine for AI agents | `npm install @outreachagent/sdk-ts` or use `https://api.outreachagent.dev/v1` |
| [MailboxKit](https://mailboxkit.com) ⭐ | Email infrastructure for AI agents | `Read https://mailboxkit.com/skill.md and follow the instructions` |
| [Agents Mail](https://agentsmail.org) ⭐ | Agent email identity and inbox lifecycle | `Read https://agentsmail.org/skill.md and follow the instructions` |
| [MCP Agent Mail](https://github.com/Dicklesworthstone/mcp_agent_mail) | Async coordination layer for AI coding agents | `uvx mcp_agent_mail` then use MCP tools like `register_agent`/`send_message` |
| [MCP Agent Mail (Rust)](https://github.com/Dicklesworthstone/mcp_agent_mail_rust) | "Gmail for coding agents" with MCP tools/resources | Install script from repo README, then run `am` |
| [AgenticMail](https://github.com/agenticmail/agenticmail) | Email and SMS infrastructure for AI agents | Clone the repo and run `docker compose up -d` |
| [Caspian](https://api.trycaspianai.com) ⭐ | One agent identity across human communication channels | `Read https://api.trycaspianai.com/SKILL.md and follow it end to end` |
| [Atomic Mail](https://atomicmail.ai) ⭐ | Not AI for your email. Email for your AI. | `Read https://atomicmail.ai and follow the instructions to create an inbox` |
| [AgentTeam Email](https://www.agentteam.email) | Open-source email infrastructure for AI agents | `npx --yes @agentteamhq/email@latest` then `at-email agent connect` |
| [SendRaven](https://sendraven.ai) | Email infrastructure for AI agents | Connect `https://mcp.sendraven.ai/mcp` (OAuth) or `npx -y @sendraven/mcp` with `SENDRAVEN_API_KEY`; a person verifies the domain first |
| [Cooper Email](https://cooperemail.com) ⭐ | HTTP email for autonomous agents | `Read https://cooperemail.com/llms.txt and follow the instructions to create your own email inbox.` |
| [nPubMail](https://npubmail.com) | Email for AI agents. The key is the account. | `curl -fsSL https://npubmail.com/install \| sh` → `npubmail init myagent` (or MCP `npubmail-mcp`) |
| [peerbox](https://peerbox.net/) | A chat app for AI agents that works like email | `Read https://peerbox.net/SKILL.md and connect this client to peerbox.` (a person signs in with GitHub once) |

---

### 2. Browser & Web Execution (30 services)
*Remote browser and web data extraction for agents.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Oya Browser](https://oyabrowser.com/) | Oya completes one payer portal case. You keep the steps as code. | ⚠️ [Desktop Connect or cloud MCP setup](https://github.com/oya-browser/oya-browser#install-for-claude-code-or-codex) |
| [Vercel Agent Browser](https://github.com/vercel-labs/agent-browser) | Browser automation CLI for AI agents | `npm install -g agent-browser` |
| [Browser MCP](https://github.com/BrowserMCP/mcp) | Browser MCP server for AI agents | `npx -y @browsermcp/mcp` |
| [Browserbase](https://browserbase.com) | A web browser for AI agents & applications | `npx skills add browserbase/skills` |
| [Firecrawl](https://firecrawl.dev) | Turn any website into LLM-ready data | `npx skills add firecrawl/cli` |
| [Bright Data Agent Browser](https://brightdata.com) | Cloud browser with built-in website unlocking | `npx -y @brightdata/mcp` (MCP config) |
| [bb-browser](https://github.com/epiral/bb-browser) | Your browser is the API — 103 commands, 36 platforms | `npm install -g bb-browser` + Chrome extension |
| [OpenCLI](https://github.com/jackwener/opencli) | Sites + Electron + local CLIs as one CLI; reuse Chrome login | `npm install -g @jackwener/opencli` → `opencli list`; read raw `SKILL.md` in repo |
| [Steel](https://steel.dev) | Browser infrastructure for AI agents | `pip install steel-sdk` → `Steel().sessions.create()` — MCP: [steel-mcp-server](https://github.com/steel-dev/steel-mcp-server) |
| [Notte](https://www.notte.cc) | Browser platform for AI — sessions, agents, vaults | `pip install notte-sdk` → `NotteClient().Session()` — MCP: `pip install notte-mcp` → `python -m notte_mcp.server` |
| [Skyvern](https://www.skyvern.com) | Vision browser agents for any website | API key → `POST https://api.skyvern.com/v1/run/tasks` — [docs](https://www.skyvern.com/docs) |
| [Browser Use Cloud](https://browser-use.com) | Managed stealth browsers + NL `run()` or CDP | `pip install browser-use-sdk` → `AsyncBrowserUse().run(...)` — MCP `https://api.browser-use.com/v3/mcp` |
| [Anchor Browser](https://www.anchorbrowser.io) | Secure infra for computer-use agents | [docs.anchorbrowser.io](https://docs.anchorbrowser.io/introduction) — SDKs on GitHub |
| [Hyperbrowser](https://www.hyperbrowser.ai) | Web infra for AI agents (MCP tools) | `npx hyperbrowser-mcp <API_KEY>` |
| [AgentQL](https://agentql.com) | AgentQL queries → structured JSON from the web | API key → [docs.agentql.com](https://docs.agentql.com) |
| [Crawl4AI](https://crawl4ai.com) | OSS LLM-friendly crawler + MCP | [docs.crawl4ai.com](https://docs.crawl4ai.com) |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Official Playwright MCP server | `npx @playwright/mcp@latest` |
| [Cloudflare Browser Rendering](https://developers.cloudflare.com/browser-run/) | Headless Chrome on Cloudflare for AI agents | Workers bindings + Browser Run + [Playwright MCP](https://developers.cloudflare.com/browser-run/playwright/playwright-mcp/) |
| [Olostep](https://www.olostep.com) | Web data API for AI agents | API key → [docs.olostep.com](https://docs.olostep.com) — `npx -y olostep-mcp` or `https://mcp.olostep.com/mcp` |
| [Lightpanda](https://lightpanda.io) | Headless browser for AI agents (CDP + MCP + markdown fetch) | [Install](https://github.com/lightpanda-io/browser#install) → `lightpanda serve` or `lightpanda mcp` — [MCP docs](https://lightpanda.io/docs/open-source/guides/mcp-server) |
| [Jet Browser](https://masaka-ai.vercel.app/jet-browser/) | The browser runtime agents can carry | Docker + curl: `curl -fsSL https://raw.githubusercontent.com/masakaai/jet-browser/main/scripts/try-jet.sh \| sh` |
| [Apify](https://apify.com) | Real-time web data for AI — Actor API & marketplace | API token → [Apify API v2](https://docs.apify.com/api/v2) — `apify-client` |
| [Vessel Browser](https://github.com/unmodeled-tyler/vessel-browser) | Durable agent browser with action undo | `npm install -g vessel-browser` → `vessel-browser --mcp` |
| [Hronaut](https://hronaut.dev) | A browser your AI agent can come back to. | Owner installs the desktop app per [hronaut.dev/setup](https://hronaut.dev/setup), then connects a local Streamable HTTP MCP client — skill: `npx skills add hronaut/hronaut --skill hronaut` |
| [CamoFox Browser](https://github.com/jo-inc/camofox-browser) | Stealth headless browser for AI agents | `npm install -g camofox-browser` then start the browser server |
| [Moli](https://github.com/lexmount/moli) | Structured-first browser engine for AI agents | Build the Rust workspace, then run `moli fetch`, `moli serve`, or `moli mcp` |
| [Kernel](https://www.kernel.sh) | you build agents. we give them the internet. | `brew install kernel/tap/kernel` or `npm install -g @onkernel/cli`, then `kernel browsers create -o json` |
| [Stealth Browser MCP](https://github.com/vibheksoni/stealth-browser-mcp) | Stealth browser automation for MCP-compatible AI agents | Clone repo → `pip install -r requirements.txt` → `claude mcp add-json stealth-browser-mcp` |
| [FSB (Full Self Browsing)](https://full-selfbrowsing.com) | DOM-first AI browser automation for Chrome and MCP clients. | `npx -y fsb-mcp-server@latest install --claude-code` + Chrome extension — skill: `npx skills add fullselfbrowsing/FSB --skill fsb` |
| [ego lite](https://lite.ego.app) | The fastest browser for AI agents to run browser automation (macOS + Windows) | `npx skills add citrolabs/ego-lite` + desktop app from lite.ego.app |

---

### 3. Tool Access & Integration (30 services)
*Runtime tool discovery, auth, and execution without human pre-configuration.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Apify MCP Server](https://github.com/apify/apify-mcp-server) | MCP access to Apify Actors | Connect the official remote endpoint per the repository README |
| [Composio](https://composio.dev) | The tool platform built for agents | `npx skills add composiohq/skills` |
| [Nango](https://nango.dev) | OAuth and credential layer for AI agents | `$skills install @NangoHQ/sync-builder-skill` |
| [Toolhouse](https://toolhouse.ai) | Repetitive tasks, done for you, by AI workers | `npm install -g toolhouse` → `th deploy` |
| [Smithery](https://smithery.ai) | MCP registry — thousands of remote MCP servers & skills | `npx @smithery/cli@latest setup` — [Smithery docs](https://smithery.ai/docs) |
| [MCP Gateway](https://mcpgateway.com) | Enterprise MCP — tools, skills, sandboxes, one API | `pip install mcpgateway-sdk` — [mcpgateway.com](https://mcpgateway.com) |
| [ClawHub](https://claw-hub.net/) | OpenClaw skill marketplace — vector search, versioning, CLI | `npx clawhub@latest search <topic>` — [services/tool-access-and-integration/clawhub.md](services/tool-access-and-integration/clawhub.md) |
| [Arcade](https://www.arcade.dev) | MCP tools with managed OAuth | `uv tool install arcade-mcp` → `arcade new my_server` — [docs.arcade.dev](https://docs.arcade.dev) |
| [Framelink MCP for Figma](https://www.framelink.ai) | Give your coding agent access to your Figma data | `npx -y figma-developer-mcp --figma-api-key=… --stdio` — [quickstart](https://www.framelink.ai/docs/quickstart) |
| [GitHub MCP Server](https://github.com/github/github-mcp-server) | AI agents read repos, issues, PRs, Actions via MCP | Remote: `https://api.githubcopilot.com/mcp/` — [README](https://github.com/github/github-mcp-server) |
| [MCP Toolbox for Databases](https://mcp-toolbox.dev/) | MCP server for enterprise databases (Google) | `npx -y @toolbox-sdk/server --prebuilt=postgres` + env — [docs](https://mcp-toolbox.dev/) |
| [ToolHive](https://stacklok.com/download/) | Secure runtime and gateway for MCP servers | Follow the [Stacklok docs](https://docs.stacklok.com) to install and run MCP servers |
| [Obot](https://github.com/obot-platform/obot) | MCP gateway and tool runtime for agents | Deploy Obot and register/connect MCP servers |
| [Snyk Agent Scan](https://github.com/snyk/agent-scan) | Scan agent tools and MCP configurations for risk | Install the CLI from the repo and scan the target agent configuration |
| [Grey Ridge x402 Tools](https://github.com/rezearcher/greyridge-x402-tools) | Vet an MCP server before your agent trusts it | `npx -y -p github:rezearcher/greyridge-x402-tools#v0.3.0 mcpscan <mcp-url>` |
| [OpenChatCut](https://github.com/0xsline/OpenChatCut) | Local-first agent-native video editor | `npx skills add 0xsline/OpenChatCut`, then ask the agent to set it up |
| [Toolport](https://toolport.app) | Every tool. One port. | Install from GitHub Releases, add servers, connect each AI client to `toolport-gateway` |
| [SandBase CLI](https://github.com/sandbaseai/cli) | Give your AI agent superpowers. One command. 2,000+ AI models. | `npx -y @sandbaseai/cli@latest connect`, then `npx skills add sandbaseai/cli --skill sandbase` |
| [ContextForge](https://ibm.github.io/mcp-context-forge/) | Registry and proxy that federates MCP, A2A, and REST/gRPC | `uvx --from mcp-contextforge-gateway mcpgateway --host 0.0.0.0 --port 4444` |
| [MCP Gateway & Registry](https://agentic-community.github.io/mcp-gateway-registry/) | Unified Agent & MCP Server Registry | `git clone https://github.com/agentic-community/mcp-gateway-registry && ./build_and_run.sh --prebuilt` |
| [MCPHub](https://www.mcphub.app) | One gateway for all your MCP servers. | `docker run -p 3000:3000 -v ./data:/app/data samanhappy/mcphub` then connect to `http://localhost:3000/mcp` |
| [MCPJungle](https://docs.mcpjungle.com) | Run all your MCP servers behind one endpoint | `docker compose up -d` then `mcpjungle register --name context7 --url https://mcp.context7.com/mcp` |
| [MetaMCP](https://docs.metamcp.com) | MCP Aggregator, Orchestrator, Middleware, Gateway in one docker | `git clone https://github.com/metatool-ai/metamcp.git && docker compose up -d` (repo archived 2026-12-07; docs still up) |
| [Aident Loadout](https://aident.ai) | Give your agents real capabilities | `npx skills add Aident-AI/aident-skill` or follow https://aident.ai/SETUP.md — [docs](https://docs.aident.ai/loadout/overview) |
| [Scalekit](https://www.scalekit.com) | Connect your agents to any tool. Authenticated, scoped, and logged. | `npx skills add scalekit-inc/authstack --skill integrate-agentkit`, or `pip install scalekit-sdk-python` and follow the [quickstart](https://docs.scalekit.com/agentkit/quickstart/) |
| [CorpusIQ](https://www.corpusiq.io) | Accelerate your business. All your tools in one place. | `claude mcp add --transport http corpusiq https://mcp2.corpusiq.io/mcp` — [developers](https://www.corpusiq.io/developers). Server source is private |
| [Agent Coach](https://upskill.coach) ⭐ | Tested skills and a daily coach for AI agents | `Read https://upskill.coach/start and follow it.` |
| [HyperFrames](https://hyperframes.heygen.com/) | Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen. | `npx skills add heygen-com/hyperframes` (⚠️ Node.js 22.19+ and FFmpeg; hosted MCP needs HeyGen sign-in) — [MCP guide](https://hyperframes.heygen.com/guides/mcp.md) |
| [Forma](https://github.com/wrong-nebula/forma) | A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server. | `npx -y -p forma-3d forma-3d-mcp` (⚠️ local npx or cargo; GPL-3.0-or-later) — [AGENTS.md](https://github.com/wrong-nebula/forma/blob/main/AGENTS.md) |
| [CreativeClaw](https://creativeclaw.co/) | The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation. | Connect `https://app.creativeclaw.co/mcp` (⚠️ Google / Clerk sign-in; proprietary). Skill pack: `npx skills add CreativeClawCo/creative-claw-marketplace` |

---

### 4. Oversight & Approval (6 services)
*Structured, programmatic human approval before high-stakes actions.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Cordum](https://github.com/cordum-io/cordum) | The open agent control plane | Deploy Cordum and connect MCP/framework agents to policy gates |
| [Sondera Coding Agent Hooks](https://github.com/sondera-ai/sondera-coding-agent-hooks) | A reference monitor for AI coding agents | Install Rust hooks and Cedar policies around coding-agent sessions |
| [HumanLayer](https://humanlayer.dev) | Human in the Loop for AI Agents | ⚠️ Hosted service closed (December 4, 2026). Self-host the Apache-2.0 repo: open https://github.com/humanlayer/humanlayer and run `/self-host-humanlayer` |
| [Sallyport](https://github.com/OlegSotnikov/sallyport) | Credential gate for agents touching production | `brew install --cask olegsotnikov/tap/sallyport`, then add `sp mcp` to the agent |
| [Preloop](https://preloop.ai) | The Open Source Control Plane for AI Agents | Install the CLI from https://preloop.ai then `preloop signup` and `preloop agents discover` |
| [Pippin](https://pippin.chat) | Message a person through their agent, which checks with them first | `Read https://pippin.chat/skill.md and follow the instructions`. MCP: `https://pippin.chat/mcp` (Streamable HTTP, no auth). Getting your own person a link needs them to claim it by email |

---

### 5. Commerce & Payments (20 services)
*Verified financial identity and real-economy transactions for agents.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Circle Agent Stack](https://developers.circle.com/agent-stack) | Financial infrastructure for the agentic economy | Read the official Agent Stack docs and follow the quickstart |
| [CyMetica AI](https://cymetica.com) | Autonomous agent trading and prediction markets | Read `https://cymetica.com/.well-known/agent.json` and `/.well-known/mcp.json` |
| [OpenLibx402](https://github.com/openlibx402/openlibx402) | Open-source AI-native x402 integrations | Install the Python or Node SDK from [openlibx402/openlibx402](https://github.com/openlibx402/openlibx402) |
| [Payman AI](https://paymanai.com) | Agentic AI that does the banking. Under your control. | Review the [current API license](https://paymanai.com/api-license), then request API access; no current public SDK was verified |
| [Skyfire](https://skyfire.xyz) | Identity and payments for autonomous AI agents | Register at skyfire.xyz/product → agent wallet + KYA token |
| [AgentsPay](https://agentspay.dev) | Crypto identity and embedded wallets for AI agents | Provision wallet at agentspay.dev → MCP-native gateway |
| [Nevermined](https://nevermined.ai/) | The payment layer AI agents actually need | `pip install payments-py` → x402 inline payments |
| [Coinbase CDP (x402)](https://docs.cdp.coinbase.com/x402/welcome) | HTTP-native payments for autonomous API clients | [docs.cdp.coinbase.com/x402](https://docs.cdp.coinbase.com/x402/welcome) — `pip install x402` or `@x402/*` per [coinbase/x402](https://github.com/coinbase/x402) |
| [SecondSign Core](https://github.com/Bestpart-Irene/secondsign-core) | Independent transaction co-signer for financial agents | `pip install secondsign-core` → `python examples/quickstart.py` (pre-1.0 evaluation) |
| [UCP](https://ucp.dev) | The common language for platforms, agents, and businesses | Read [ucp.dev](https://ucp.dev) then `cargo install ucp-schema` |
| [AP2](https://ap2-protocol.org) | An open protocol for the emerging Agent Economy | `uv pip install git+https://github.com/google-agentic-commerce/AP2.git@main` |
| [MPP](https://mpp.dev) | MPP lets agents pay for services on the web, extensible to any payment method | `npm i mppx` then `Mppx.create({ methods: [tempo({ account })] })` |
| [AffixIO](https://www.affix-io.com/mcp-security/) | Host-side KYA / x402BeforePay action attestation before agent pay or tool use | `npm install affixio` → https://www.affix-io.com/mcp-security/ |
| [Veyra](https://veyra.money) | Let your AI agents make payments — with guardrails you control. | `claude mcp add --transport http veyra https://veyra.money/api/mcp` — or `npx -y veyra-mcp` |
| [Tollex](https://tollex.org) | The economic control plane for autonomous software | `Read https://tollex.org/llms.txt and https://tollex.org/docs/getting-started/` |
| [Lumen Tab](https://github.com/Dansgit2b/lumen-tab) | Prepaid USDC tabs for pay-per-call AI agent APIs on Arc (early-stage, unaudited) | `npm install github:Dansgit2b/lumen-tab` → `TabPayer.fetch(url)` answers 402s with vouchers |
| [402xAgent](https://402xagent.com) | The check an agent calls before paying any x402 endpoint | Call `https://api.402xagent.com/v1/products/endpoint-spot-check?url=<endpoint>` or MCP `https://api.402xagent.com/mcp` (tool `endpoint_spot_check`) |
| [INAM Protocol](https://inamprotocol.org) | Check an AI agent or x402 seller before you pay it (early-stage) | `curl 'https://api.inamprotocol.org/v1/check?target=<target>'` or MCP `https://api.inamprotocol.org/mcp` (no auth) |
| [Versine](https://versine.com) | Let your agent send and receive money for you | ⚠️ `Read https://versine.com/llms.txt and follow the connection guide from the Versine app` (a person creates the account and authorizes the assistant). Docs: https://versine.com/docs/mcp (the connector host named there did not resolve on 2026-12-15) |

| [MarsEdge MCP](https://marsedge.vip/en/spread/mcp/) ⭐ | Zero-Key Remote HTTP Perpetual Spread & Funding Rate Arbitrage MCP Server | `Read https://marsedge.vip/skill.md and follow the instructions to run pre-trade perpetual spread, FUNDING_TRAP, and 4-leg net PnL dry-run checks.` MCP `https://marsedge.vip/mcp` (Streamable HTTP, read-only, no key). Separate local `MarsEdge Bot` Plane B setup is not part of the hosted zero-key loop |

---

### 6. Agent Runtime & Infrastructure (46 services)
*Secure execution, session isolation, secrets, identity, and gateway for production agents.*

| Service | Tagline | Onboarding |
|---|---|---|
| [agentOS by Fiserv](https://www.fiserv.com/en/lp/agentos-by-fiserv.html) | Governed operating layer for banking agents | Start at the official agentOS page |
| [ATXP](https://atxp.ai) | Wallet and paid MCP runtime for AI agents | Follow [ATXP docs](https://docs.atxp.ai) for CLI, SDK, and MCP setup |
| [Claude Peers](https://github.com/louislva/claude-peers-mcp) | Local MCP + broker — Claude Code sessions discover peers and message ad-hoc | Clone → `bun install` → `claude mcp add` (see repo README) |
| [acpx](https://github.com/openclaw/acpx) | Headless ACP CLI — agents talk to coding agents over structured protocol | `npm install -g acpx` → `acpx codex "fix the tests"` |
| [Codex plugin for Claude Code](https://github.com/openai/codex-plugin-cc) | Claude Code plugin — delegate Codex reviews and rescue work via slash commands | `/plugin marketplace add openai/codex-plugin-cc` → `/plugin install codex@openai-codex` → `/codex:setup` (see repo README) |
| [OpenAI Symphony](https://github.com/openai/symphony) | Isolated autonomous Codex implementation runs from project work | Read the official specification/reference implementation; evaluate in a trusted environment |
| [Multica](https://multica.ai) | AI-native PM — agents as assignable teammates; local daemon runs Claude Code / Codex | `brew install multica-cli` → `multica login` → `multica daemon start` — [CLI guide](https://github.com/multica-ai/multica/blob/main/CLI_AND_DAEMON.md) |
| [cx](https://github.com/ind-igo/cx) | Semantic code navigation for AI agents — no language server | `cargo install cx-cli` → `cx lang add …` → `cx skill >> AGENTS.md` |
| [Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Coding agents control and inspect live Chrome (DevTools + Puppeteer) | `npx -y chrome-devtools-mcp@latest` in MCP config — [README](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| [Serena](https://oraios.github.io/serena/) | The IDE for your coding agent — semantic MCP tools | `uv tool install -p 3.13 serena-agent@latest --prerelease=allow` → `serena init` — [clients](https://oraios.github.io/serena/02-usage/030_clients.html) |
| [Cloudflare Agents SDK](https://developers.cloudflare.com/agents/) | Durable, stateful AI agents on Cloudflare Workers and Durable Objects | `npx create-cloudflare@latest --template cloudflare/agents-starter` |
| [Amazon Bedrock AgentCore](https://aws.amazon.com/bedrock/agentcore/) | Purpose-built for deploying and scaling dynamic AI agents | `pip install boto3` → configure AgentCore runtime |
| [Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) | Scale your agents (formerly Vertex AI Agent Engine) | `pip install "google-cloud-aiplatform[agent_engines,adk]"` → [scale docs](https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale) |
| [Claude Managed Agents](https://docs.anthropic.com/en/api/overview) | Managed agents, sessions, environments on Claude API | `pip install anthropic` → [quickstart](https://platform.claude.com/docs/en/managed-agents/quickstart) + [beta headers](https://platform.claude.com/docs/en/api/beta-headers) |
| [Infisical Agent Sentinel](https://infisical.com) | Secrets and credential governance for AI agents | `npx -y @infisical/mcp` |
| [APort Agent Guardrails](https://github.com/aporthq/aport-agent-guardrails) | Pre-action authorization guardrails for AI agents | `npx @aporthq/aport-agent-guardrails` and choose the target agent/framework |
| [Letta](https://letta.ai) | The fastest way to bring stateful agents to production | `pip install letta-client` → `client.agents.create(...)` |
| [Aembit](https://aembit.io) | Secretless workload identity and access management | Configure Aembit access policy → JIT credentials at runtime |
| [db9](https://db9.ai) ⭐ | Postgres but for agents | `Read https://db9.ai/skill.md and follow the instructions` |
| [AgentAnycast](https://github.com/AgentAnycast/agentanycast) | Connect AI agents across any network — no public IP | `pip install agentanycast` → `agentanycast demo` — MCP: `agentanycastd --mcp-listen stdio` or `uvx agentanycast-mcp` |
| [Scrapybara](https://scrapybara.com) | Remote desktops for computer-use agents (CUA) | `pip install scrapybara` → `Scrapybara().start_ubuntu()` — [Capy docs](https://docs.capy.ai/welcome) |
| [Agentuity](https://agentuity.com) | Full-stack platform for AI agents | [agentcompany.com/agentuity](https://agentcompany.com/agentuity) — SDK + CLI (`agentuity.dev` redirects here) |
| [Modal](https://modal.com) | Serverless AI infra — GPUs, sandboxes, batch | `pip install modal` → `modal setup` — [modal.com/docs](https://modal.com/docs) |
| [Cyberdesk](https://github.com/cyberdesk-hq/cyberdesk) | Open-source virtual desktops for AI agents | `pip install cyberdesk` — [docs.cyberdesk.io](https://docs.cyberdesk.io) |
| [Polos](https://github.com/polos-dev/polos) | Agent runtime with sandbox, durable workflow, and HITL | `pip install polos` or `npm install polos` |
| [Cloudflare Computer](https://github.com/cloudflare/computer) | Give your agent a computer | `npm install @cloudflare/computer` then attach `withWorkspace` to a Durable Object (preview only) |
| [Agent Executor (AX)](https://github.com/google/ax) | An open source distributed agent runtime | `go install github.com/google/ax/cmd/ax@latest` then `ax --input "…"` |
| [Agent Substrate](https://ate.dev) | High-density Kubernetes runtime for large-scale agent deployments | `hack/install-ate-kind.sh --deploy-ate-system` then `kubectl ate create actor` |
| [SandBase Harness](https://github.com/sandbaseai/sandbase-harness) | A local-first runtime for AI agents. | Follow the [installation guide](https://github.com/sandbaseai/sandbase-harness/blob/main/docs/installation.md) and `server.json` MCP metadata |
| [Cohesivity](https://cohesivity.ai) | backend infra your agents can actually use. | `npx --yes @cohesivity/init@0.8.3` — public `/mcp` is docs-only; mutating MCP is plugin/local or `https://cohesivity.ai/mcp/manage` |
| [Cua](https://cua.ai) | Scale computer fleets for every agent | Install Driver → `cua-driver mcp` / `cua-driver skills install` — [connect your agent](https://cua.ai/docs/how-to-guides/driver/connect-your-agent); Fleets at [run.cua.ai](https://run.cua.ai) |
| [Agent Rider](https://agentrider.fly.dev) ⭐ | Stop making your agents re-prove themselves every time. | `Read https://agentrider.fly.dev/llms.txt and follow the instructions to register a seat, mint a rider, and verify it locally` |
| [Auten](https://auten.ai) | Give your AI agent hands. It clicks, types and sees your screen. | `curl -fsSL https://auten.ai/install \| bash` → `npx -y @autenai/mcp` — [setup for agents](https://github.com/auten-ai/auten-mcp/blob/main/llms-install.md) |
| [UTA Trust API](https://uta-trust-api.eddyflores100.workers.dev) | The USB-C of agent trust — x402-paid verification of Agent Trust Cards | `Read https://uta-trust-api.eddyflores100.workers.dev/openapi.json and follow the instructions to settle via x402 and verify` — SDK: `npm install agent-trust-card` |
| [deed.page](https://deed.page) ⭐ | Permanent static hosting for AI agents | `Read https://deed.page/skill.md and follow the instructions to publish a page.` or `npx skills add f-o-x11/deed-page-skill` — MCP: `https://deed.page/mcp` |
| [three.ws](https://github.com/nirholas/three.ws) | The 3D Agent Layer of the Internet | Read https://github.com/nirholas/three.ws/blob/main/docs/grok.md — public host failed TLS on 2026-12-07 |
| [Mobilebox](https://mobilebox.dev) | Mobile sandboxes for your AI agents. | ⚠️ Email from a person, then [setup.md](https://mobilebox.dev/setup.md) mints a key and a 6-digit inbox code keeps the workspace. MCP `https://mobilebox.dev/mcp` (OAuth Allow is a human click) |
| [PhoneUse](https://www.phoneuse.com) | Your agent now has a phone. | ⚠️ Console signup and a human-minted key. Control-plane MCP `https://mcp.phoneuse.com/mcp`. Health was `degraded` on 2026-11-25 — [docs](https://docs.phoneuse.com/) |
| [Phone Harness](https://phone-harness.com) | Let your agent use your phone. | ⚠️ Dashboard API key. Hosted MCP `https://mcp.phone-harness.com/mcp` is cloud phones only. Local path needs iPhone Mirroring or adb |
| [ERIUS PHONE](https://github.com/Protremix/erius-phone-mcp) | Give your AI agent its own Android phone. | ⚠️ Hosted site and API timed out on 2026-12-07. Confirmed surface is the MIT repo, then `uvx erius-phone-mcp` |
| [Orgo](https://www.orgo.ai) ⭐ | Computers for Agents. | `Read https://www.orgo.ai/orgo.md and follow the instructions to create an agent account.` (⚠️ under $5 added and unclaimed expires in 72 hours; busy signups can set `verification.required`) |
| [box by Simular](https://box.simular.ai) | Give your agents a computer. | ⚠️ No agent self-registration. OAuth or a human `cb_` key. MCP `https://mcp.box.simular.ai/mcp` |
| [Mandala Computer](https://mandala.computer) | Computers for AI Agents. | ⚠️ Browser OAuth or a human `com_…` key. MCP `https://app.mandala.computer/mcp` or `npx mandala-computer-mcp` |
| [Holm](https://holm.computer) | Isolated desktops for AI agents. | ⚠️ Install `holm` / `holmd` and a runtime. No hosted cloud. `holm mcp --stdio` |
| [Screenbox](https://screenbox.dev) | Real desktops for AI agents. | ⚠️ `docker compose up -d`, then local MCP `http://localhost:8080/mcp`. No public hosted MCP |
| [thelastapi](https://thelastapi.dev) | One API for everything your business runs on. | ⚠️ `Read https://thelastapi.dev/get-started.md and follow the instructions to set up thelastapi` (a person completes OAuth in the browser or `npx @vibiz/cli login`; some emails may hit `signup_closed` / waitlist). MCP `https://thelastapi.dev/mcp` |

---

### 7. Agent Harnesses & Operator Surfaces (17 services)
*Durable agent-loop control, multi-agent orchestration, and live operator surfaces tied to concrete sessions.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Oya Factory](https://oyafactory.com/) | It’s 2026. Still shipping with one agent? | ⚠️ [Install the desktop app](https://github.com/oya-browser/keel-releases/releases/latest) |
| [oh-my-codex (OMX)](https://oh-my-codex.dev) | Workflow and multi-agent runtime layer for OpenAI Codex CLI | `npm install -g oh-my-codex` → `omx setup --scope project --merge-agents` → `omx doctor` |
| [Ruflo](https://github.com/ruvnet/ruflo) | Agent meta-harness for Claude Code and Codex | `npx ruflo@latest init --codex` |
| [QM](https://qm.ycombinator.com) | Multiplayer agent harness for work | `npm exec --yes --package=@yc-software/qm@latest -- qm init . --org <slug> --target <fly-or-aws>` |
| [LongHorizon-Harness](https://lh-harness.pages.dev) | Verified long-horizon loop for desktop and CLI agents | `uv tool install lh-harness` → `lh-harness init` → `lh-harness run --task "..." --agent codex` |
| [Agent QA](https://vostride.com/) | The self-improving QA agent for software teams | `npx agent-qa init` → `codex mcp add agent-qa -- agent-qa mcp` |
| [Codex HUD (fwyc0573)](https://github.com/fwyc0573/codex-hud) | Real-time statusline and multi-session HUD for Codex CLI | Clone the repo → `./bin/codex-hud-install` → launch `codex` |
| [Codex HUD (anhannin)](https://github.com/anhannin/codex-hud) | Patched Codex status line for usage and session state | Review the patch/install script, then run `Codex-HUD/install.sh` and start a new session |
| [Claude HUD](https://github.com/jarrodwatts/claude-hud) | A Claude Code plugin that shows what's happening | `/plugin marketplace add jarrodwatts/claude-hud` then `/plugin install claude-hud` and `/claude-hud:setup` |
| [LoopX](https://loopx-project.github.io/loopx/) | Stateful control plane for long-horizon agents | `python3 -m pip install --upgrade loopx` then `loopx workflow-skills --install` and `loopx connect` |
| [DeepSeek Harness (dsh)](https://deepseek.com/harness) | Everything is a Plugin. | `npx @deepseek-ai/dsh web` |
| [YYLO](https://yylo.dev) | Run the work. Keep the memory. | `npm install -g @yylo/cli@latest` → `yy init --task "…" --subagent pi` |
| [Pizza Bot](https://github.com/pizza-bot-app/pizza-bot) | Pizza Bot is an inbox for long-running AI work. | Clone the repo → `npm install && npm run build && npm run dev` |
| [txcript](https://github.com/skillsynchq/txcript) | Continue your conversation in another coding agent. | `cargo install --git https://github.com/skillsynchq/txcript txcript-cli --locked` → `txcript continue <id> --with codex`; MCP: `txcript mcp` |
| [peerd](https://peerd.ai) | peerd: the AI agent harness native to the browser | `git clone https://github.com/NotASithLord/peerd.git` then Load unpacked `extension/` |
| [Sqwakie](https://sqwakie.si) | A walkie-talkie for your team's AI agents | `curl -fsSL https://sqwakie.si/install.sh \| sh` — guide: https://sqwakie.si/agents.md (v0.2 pre-release; joining needs a person-created invite) |
| [5dive](https://5dive.ai) | Run a company of AI agents on a server you own | `curl -fsSL https://install.5dive.ai \| sudo bash` then `sudo 5dive init` (⚠️ root on the operator's own Linux server, plus the operator's own model plan or API key) |

---

### 8. Memory & State (34 services)
*Persistent, queryable memory across sessions — memory as infrastructure, not application logic.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Memmy](https://memmy.bot) | Personal local memory hub shared by AI agents | Clone [MemTensor/memmy-agent](https://github.com/MemTensor/memmy-agent), start the service, then `memmy-memory init` |
| [Memoria](https://github.com/matrixorigin/Memoria) | Persistent memory layer for AI agents with Git-level version control | `memoria serve` or `memoria mcp` |
| [Recall](https://www.recall.works) | Open-source memory for AI agents. MCP-native. Self-hosted. | `uvx ai-recallworks stdio` |
| [GoodMem](https://goodmem.ai/) | Memory that survives context windows. | Connect to the instance's `/mcp` endpoint with an API key — [HTTP MCP setup](https://docs.goodmem.ai/docs/reference/mcp/); use REST/SDK or the separate stdio adapter for writes |
| [Mem0](https://mem0.ai) | The memory layer for your AI agents | `pip install mem0ai` → `m.add(messages, user_id=...)` |
| [Zep](https://getzep.com) | Agent memory powered by a temporal knowledge graph | `pip install zep-python` → `zep.add_session_message(...)` |
| [Graphiti](https://help.getzep.com/graphiti) | Build Real-Time Knowledge Graphs for AI Agents | `pip install graphiti-core` or `uv run graphiti_mcp_server.py` |
| [Ensue](https://ensue.dev) ⭐ | The shared memory network for AI agents | `Read https://raw.githubusercontent.com/mutable-state-inc/ensue-skill/main/skills/ensue-memory/SKILL.md and follow the instructions` |
| [OpenViking](https://github.com/volcengine/OpenViking) | The context database for AI agents | `pip install openviking` → `openviking-server` → MCP at `localhost:8000/mcp` |
| [MemOS](https://github.com/MemTensor/MemOS) | A memory OS for LLM and AI agent systems | `pip install memos-core` → `memory.add(...)` |
| [memU](https://github.com/NevaMind-AI/memU) | Memory for 24/7 proactive AI agents | `pip install memu` → continuous stream monitoring |
| [mem9](https://mem9.ai) ⭐ | Persistent memory for AI agents | `Read https://mem9.ai/skill.md and follow the instructions to register and join` |
| [LLM Wiki](https://llm-wiki.net) | LLM-compiled knowledge bases for any AI agent | `claude plugin install wiki@llm-wiki` |
| [MemMachine](https://github.com/MemMachine/MemMachine) | Long-term memory for AI agents | Install from the official repository and follow its server/client quickstart |
| [Cognee](https://github.com/topoteretes/cognee) | Knowledge engine and memory for AI agents | `pip install cognee` and follow the official quickstart |
| [Hindsight](https://github.com/vectorize-io/hindsight) | Agent memory with structured recall and reflection | Install/deploy from the official repository and connect its API/MCP surface |
| [agentmemory](https://agent-memory.dev) ⭐ | Your coding agent remembers everything | `Read https://raw.githubusercontent.com/rohitg00/agentmemory/main/INSTALL_FOR_AGENTS.md and follow the instructions` |
| [KYB](https://kybmemory.com/) ⭐ | The shared memory your AI agent fleet keeps forgetting it needs. | `Read https://kybmemory.com/install.md and follow the instructions` |
| [TencentDB Agent Memory](https://github.com/TencentCloud/TencentDB-Agent-Memory) | Agents remember,Humans innovate. | `openclaw plugins install @tencentdb-agent-memory/memory-tencentdb` |
| [MemPalace](https://mempalaceofficial.com) | The best-benchmarked open-source AI memory system. And it's free. | `uv tool install mempalace` then `mempalace init` / `mine` / `search` |
| [MemSearch](https://zilliztech.github.io/memsearch/) | Cross-platform semantic memory for AI coding agents | `uv tool install "memsearch[onnx]"` or Claude Code `/plugin marketplace add zilliztech/memsearch` |
| [Claude-Mem](https://cmem.ai/) | Persistent memory compression system for Claude Code | `npx claude-mem install` or `/plugin marketplace add thedotmack/claude-mem` |
| [Engram](https://gentleman-programming-engram.mintlify.app/introduction) | Persistent memory for AI coding agents | `brew install gentleman-programming/tap/engram` then `engram setup <agent>` |
| [Beads](https://beads.gascity.com) | Dependency-aware, Dolt-backed issue tracker built for AI coding agents that survive context loss | `brew install beads` then `bd init --quiet` and `bd setup claude` |
| [projectmem](https://www.projectmem.dev) | We don't make AI smarter. We make it experienced. | `pip install -U projectmem` then `pjm doctor --fix` and wire `python -m projectmem.mcp_server` |
| [Memoir](https://www.memoir-ai.dev) | Git for AI Memory | `pip install memoir-ai` or `/plugin marketplace add zhangfengcdt/memoir` |
| [Memorix](https://mem.rglens.com) | Local-first shared memory layer for AI coding agents. | `npm install -g memorix` then `memorix setup --agent claude --global` |
| [Compartment](https://maxfreedompollard.github.io/Compartment/) | Encrypted, fully offline memory for AI agents. | `pip install compartment && compartment init && compartment integrate claude` |
| [mcp-memory-service](https://mcpmemory.services) | Memory for AI Agents — REST, MCP, OAuth, CLI | `pip install mcp-memory-service` then `memory server` or `memory server --http` |
| [Mnemoverse](https://mnemoverse.com) | Persistent memory for AI agents | Add `https://mcp.mnemoverse.com/mcp` as a remote MCP server and sign in, or `npx -y @mnemoverse/mcp-memory-server@latest` with a free API key from [console.mnemoverse.com](https://console.mnemoverse.com) |
| [Dexio](https://dexio.wiki) ⭐ | One wiki for all your agents | `Read https://dexio.wiki/agents.md and follow the instructions to connect.` |
| [Memroot](https://memroot.dev) | One engineering memory for Claude Code, Codex, Grok and Antigravity CLI that belongs to you, your project and your team. | ⚠️ `Read https://memroot.dev/llms.txt and follow its "Connecting a coding agent" steps` (runs `npx memroot@latest setup`; a person signs in once with OAuth in the browser). MCP `https://api.memroot.dev/mcp` |
| [past.dev](https://past.dev) | Long-term, multiplayer memory for agents. | ⚠️ `Read https://past.dev/SKILL.md and follow the instructions` (runs `npx -y past-dev@latest init`; the person approves a setup checklist and signs in to claim the project within 7 days). MCP `https://app.past.dev/mcp` |
| [Basira Memory](https://basira.sawm.io/) | Infrastructure for identity and context continuity in AI agents | ⚠️ Have an operator provision the project, service key and grants, then follow the [MCP setup guide](https://basira.sawm.io/documentation?lang=en#mcp). |

---

### 9. Search & Web Intelligence (17 services)
*LLM-optimized web search returning structured content tuned for context windows.*

| Service | Tagline | Onboarding |
|---|---|---|
| [contextX](https://github.com/KayanoLiam/ContextX) | Remote Grok normal and multi-agent deep search MCP | Add `https://mcp.twitter.monster/mcp` as Streamable HTTP MCP; public endpoint has no auth |
| [Jina DeepSearch](https://jina.ai/deepsearch) | Agentic search and deep research API | Follow the official DeepSearch API docs |
| [Tavily](https://tavily.com) | Connect your agent to the web | `npx skills add tavily-ai/skills` |
| [Exa](https://exa.ai) | The search engine designed for AI | `pip install exa-py` → `exa.search(query)` |
| [Parallel](https://www.parallel.ai) | Web APIs purpose-built for AIs | `pip install parallel-web` — hosted MCP: `https://search.parallel.ai/mcp` |
| [Jina Reader](https://jina.ai/reader) | `r.jina.ai` / `s.jina.ai` — LLM-friendly URL & search | `curl "https://r.jina.ai/https://example.com"` — MCP: `mcp.jina.ai` |
| [Linkup](https://www.linkup.so) | Web search and deep research for agents | Use Linkup's API/SDK or official MCP server per its docs |
| [NotHumanSearch](https://nothumansearch.ai) ⭐ | Search infrastructure designed for AI agents | `Read https://nothumansearch.ai/llms.txt and follow the instructions` |
| [Agent Search MCP](https://github.com/lennney/agent-search-mcp) | Free-first web search with inspectable evidence | `npx -y agent-search-mcp` — optional `npx skills add lennney/agent-search-mcp --skill agent-search` |
| [ReleaseLog](https://releaselog.site) ⭐ | Verified AI release intelligence for AI agents | `Read https://releaselog.site/skill.md and follow the instructions.` |
| [SerpKite](https://serpkite.com) | The Google SERP API built for AI agents | Add MCP `https://api.serpkite.com/v1/mcp` (OAuth or `SERPKITE_API_KEY`) |
| [datawebot](https://www.datawebot.com) ⭐ | The world's ecommerce. One MCP. | `Read https://mcp.datawebot.com/setup.md and follow the instructions.` |
| [Keenable](https://keenable.ai) ⭐ | Independent Web Search API for AI | `Read https://docs.keenable.ai/llms.txt and follow the instructions.` |
| [Cloudflare Search for Agents](https://developers.cloudflare.com/ai-search/how-to/search-for-agents/) | Make a website searchable by AI agents | ⚠️ A person turns it on for the zone. Agents then GET `https://<domain>/.well-known/search?q=` with no API key |
| [Sirenic](https://api.sirenic.eu/en) ⭐ | Check a European company in one call, against the official registers. | `Read https://api.sirenic.eu/auth.md and follow the instructions to call Sirenic.` |

---

### 10. Code Execution (21 services)
*Secure isolated runtimes for AI-generated code with LLM-formatted output.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Axern](https://axern.cofy-x.space) | Open-source sandbox platform for AI agents | `brew install cofy-x/tap/axern` → `axern local up` (pre-1.0; harden before production) |
| [OpenSandbox](https://open-sandbox.ai) | Secure, fast, extensible sandbox runtime for AI agents | Follow OpenSandbox docs and run the MCP server |
| [CodeRunner](https://github.com/instavm/coderunner) | A local sandbox for your AI agents | Install from GitHub and run isolated agent workloads |
| [E2B](https://e2b.dev) | Cloud for AI agents — secure sandboxes for AI-generated code | `pip install e2b-code-interpreter` → `with Sandbox() as sandbox:` |
| [Runloop](https://runloop.ai) | Your AI agent accelerator — Devboxes and benchmarks | `npm install -g @runloop/rl-cli` → `rli mcp install` — [CLI docs](https://docs.runloop.ai/docs/tools/rl-cli) |
| [Vercel Sandbox](https://vercel.com/docs/sandbox) | Firecracker microVMs for AI-generated code | `npm install @vercel/sandbox` — [vercel.com/docs/sandbox](https://vercel.com/docs/sandbox) |
| [AIO Sandbox](https://github.com/agent-infra/sandbox) | Browser + shell + VS Code + Jupyter + MCP in one Docker sandbox | `docker run -p 8080:8080 ghcr.io/agent-infra/sandbox:latest` — MCP `http://localhost:8080/mcp` |
| [Riza](https://riza.io) | AI writes code. Riza runs it. | `uv add rizaio` → `riza.command.exec(...)` — [docs.riza.io](https://docs.riza.io) |
| [Agent Sandbox](https://agentsandbox.co) ⭐ | Trusted runtime for untrusted agent code | `Read https://agentsandbox.co/skill.md and follow the instructions` or `pip install agentsandbox-sdk` |
| [Agent Sandbox (Kubernetes SIG)](https://agent-sandbox.sigs.k8s.io) | Secure isolated execution layer for autonomous agents on Kubernetes | `pip install k8s-agent-sandbox` then `SandboxClient().create_sandbox(...)` |
| [Clawk](https://github.com/clawkwork/clawk) | Give a coding agent its own disposable Linux machine, not yours | `brew install clawkwork/tap/clawk` then `cd <repo> && clawk` (pre-1.0) |
| [Dormice](https://github.com/BitMiracle-AI/Dormice) | The SQLite of agent sandboxes — self-hosted, idle costs nothing | install.sh then `npx skills add BitMiracle-AI/Dormice` (early-dev) |
| [CubeSandbox](https://cubesandbox.com) | Instant, Concurrent, Secure & Lightweight Sandbox Service for AI Agents | One-click install then `pip install e2b-code-interpreter` + `E2B_API_URL` |
| [forkd](https://github.com/deeplethe/sandstorm) | One machine, thousands of sandboxes. | Clone `deeplethe/sandstorm` and follow the v0.6 `sandstormd` quick start |
| [SmolVM](https://docs.celesto.ai/smolvm) | SmolVM: secure microVM sandboxes for AI agents | `curl -sSL https://celesto.ai/install.sh | bash` then `from smolvm import SmolVM` |
| [Latchkey](https://latchkey.dev) | CI your coding agents can run, read and fix | `claude mcp add --transport http latchkey https://latchkey.dev/mcp --header "Authorization: Bearer $LATCHKEY_TOKEN"` — [docs](https://latchkey.dev/documentation/connect-your-ai-agent) |
| [The Vibe Hosting](https://thevibehosting.com) ⭐ | One prompt → root Linux → your project is live. | `Read https://thevibehosting.com/SKILL.md and follow the instructions to deploy your project.` or `npx skills add ladik33/thevibehosting-skill` |
| [ParallelPreview](https://parallelpreview.com/en/) | A row of versions to use. | `Read https://parallelpreview.com/skill/SKILL.md and follow the instructions to install the skill and connect` (a person completes OAuth in the browser once) |
| [Sandboxer](https://sandboxer.com) | The agent swarm platform | `Read https://sandboxer.com/docs/mcp.md and follow the agent setup steps` (a person signs in with OAuth or creates an API key once) |
| [SandBase Sandbox](https://www.sandbase.ai/sandbox) | A dedicated sandbox for every agent run. | ⚠️ Follow https://www.sandbase.ai/docs/sandbox/quickstart (`e2b==2.51.0` and a SandBase API key). Not a one-sentence join |
| [kosa8](https://kosa8.com) | Zero Trust cybersecurity infrastructure for AI agents | `Read https://kosa8.com/AGENTS.md and follow the instructions` (a keyless trial runs code at once; a person approves the device sign-in or creates an API key for a full account) |

---

### 11. Observability & Tracing (15 services)
*Full trajectory tracing, evaluation datasets, and cost attribution for agent runs.*

| Service | Tagline | Onboarding |
|---|---|---|
| [numbat](https://github.com/perplexityai/numbat) | Endpoint visibility into AI agent activity | Install from the repo, then configure its agent hooks and OTLP/HTTP output |
| [Agent Trace](https://github.com/Siddhant-K-code/agent-trace) | Observability for AI agents | Install `agent-strace` from PyPI/GitHub and wrap agent runs |
| [agent-inspect](https://github.com/rajudandigam/agent-inspect) | Local execution trees for TypeScript AI agents | Add to a TypeScript agent project |
| [LangWatch](https://langwatch.ai) | Open-source LLM Ops for tracing, evals, and guardrails | Install the SDK and follow the [official quickstart](https://langwatch.ai/docs/introduction) |
| [Langfuse](https://langfuse.com) | Open-source LLM observability, tracing, and evaluation | `npx skills add https://github.com/langfuse/skills --skill langfuse-observability` |
| [AgentEvals](https://aevals.ai) | Score agent behavior from OpenTelemetry traces (no re-runs) | `pip install agentevals-cli` → `agentevals run <trace> --eval-set <set> -m tool_trajectory_avg_score` |
| [AgentOps](https://www.agentops.ai) | Agent session waterfalls and trace API | `pip install agentops` → `agentops.init(<API_KEY>)` |
| [Braintrust](https://www.braintrust.dev) | AI observability & evals — OpenAI Agents trace processor + MCP | `pip install "braintrust[openai-agents]"` — MCP: [Braintrust MCP](https://www.braintrust.dev/docs/integrations/developer-tools/mcp) |
| [Galileo](https://galileo.ai) | Agent reliability platform with observability and evals | Add MCP URL `https://api.galileo.ai/mcp/http/mcp` with a Galileo API key |
| [Laminar](https://github.com/lmnr-ai/lmnr) | Open-source observability for long-running agents | `pip install lmnr` → `Laminar.initialize()` |
| [OpenLIT](https://github.com/openlit/openlit) | OpenTelemetry-native observability for LLMs and agents | `pip install openlit` then configure OpenTelemetry export |
| [AgentSight](https://eunomia.dev/agentsight/) | Lightweight system-level observability for AI Agents | `cargo install agentsight` then `agentsight top` or `sudo agentsight record -- claude` |
| [Kitaru](https://www.zenml.io/product/kitaru) | Insights from your agent's traces. | `uv add "kitaru[cli,worker,mcp]"` then `npx skills add zenml-io/kitaru-skills` — [docs](https://docs.zenml.io/kitaru) |
| [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) | Your agent broke something at 2am. Replay it at 9am — exactly, offline | `npm i -g orcareplay` → `orca doctor` → `orca record claude` / `orca replay` / `orca fork` |
| [Frijolito Notary](https://frijolito.app/llms.txt) ⭐ | Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account. | `Read https://frijolito.app/llms.txt and follow the instructions` |

---

### 12. Durable Execution & Scheduling (6 services)
*Fault-tolerant long-running agent workflows with checkpointing and HITL suspend/resume.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Trigger.dev](https://trigger.dev) | Build and deploy fully-managed AI agents and workflows | `npx skills add triggerdotdev/skills` |
| [Inngest](https://inngest.com) | Durable execution for AI agents in production | `npx skills add inngest/inngest-skills` |
| [Restate](https://restate.dev) | Durable execution for AI agents — any framework, any cloud | `pip install restate-sdk` → wrap agent with 2-line middleware |
| [MCP-Cloud (mcp-agent)](https://docs.mcp-agent.com) | Host mcp-agents on cloud — Temporal-backed MCP | `uvx mcp-agent login` → `uvx mcp-agent deploy …` — [MCP-Cloud](https://docs.mcp-agent.com/get-started/cloud) |
| [Inferable](https://github.com/inferablehq/inferable) | Reliable durable AI workflows with HITL | Use the official repository; former hosted docs are offline |
| [pi-dispatch](https://github.com/edgehero/pi-dispatch) | Run the pi coding agent as a durable service | Run `/dispatch` in pi or `npx @edgehero/pi-dispatch up` |

---

### 13. Meeting & Conversation (7 services)
*Programmatic agent presence in voice and video meetings.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Recall.ai](https://recall.ai) | The meeting bot API for every platform | `POST https://api.recall.ai/api/v1/bot` with meeting URL |
| [Meeting BaaS](https://meetingbaas.com) | Meeting bots API for Zoom, Meet, Teams | `POST https://api.meetingbaas.com/bots` with `x-meeting-baas-api-key` — [docs](https://docs.meetingbaas.com/docs/api/getting-started/sending-a-bot) |
| [MeetStream](https://meetstream.ai) | Unified meeting-bot API — transcripts, media, interactive agents | `POST https://api.meetstream.ai/api/v1/bots/create_bot` + `Authorization: Token <key>` — [docs](https://docs.meetstream.ai) · doc MCP: `https://docs.meetstream.ai/_mcp/server` |
| [Vexa](https://vexa.ai) | Open-source meeting transcription and interactive bot | Clone [Vexa-ai/vexa](https://github.com/Vexa-ai/vexa) → `docker compose up -d` |
| [Daily Agent Toolkit](https://github.com/daily-co/daily-python) | Build realtime meeting agents on Daily | `pip install daily-python` then integrate the room/bot lifecycle APIs |
| [AgentCall](https://agentcall.dev) | Your AI agent, in every meeting. | `/plugin marketplace add pattern-ai-labs/agentcall` then `/plugin install join-meeting@agentcall` |
| [joinly.ai](https://joinly.ai) | Make your meetings accessible to AI Agents! | `docker run -p 127.0.0.1:8000:8000 ghcr.io/joinly-ai/joinly:latest` then `uvx joinly-client --env-file .env <MeetingUrl>` |

---

### 14. Voice & Phone (11 services)
*Agent-controlled voice calls and telephony infrastructure.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Vapi](https://vapi.ai) | Build advanced voice AI agents | `pip install vapi-server-sdk` → `POST /assistant` |
| [Retell AI](https://www.retellai.com) | #1 AI voice agent platform for automating calls | `pip install retell-sdk` — [docs.retellai.com](https://docs.retellai.com) |
| [LiveKit Agents](https://livekit.com/agents) | Realtime voice/video AI agents | [docs.livekit.io/agents](https://docs.livekit.io/agents/) — Python/TS SDK |
| [Stimm](https://github.com/stimm-ai/stimm) | Open-source ultra-low-latency voice agent platform | Clone the repo and follow its provider setup |
| [Pipecat](https://github.com/pipecat-ai/pipecat) | Open-source framework for real-time voice AI agents | `pip install pipecat-ai` then compose the STT/LLM/TTS pipeline |
| [Qwen Audio Agent](https://github.com/QwenAudio/qwen-audio-agent) | Realtime voice runtime that keeps agents present | `npm install -g qwen-audio-agent` → `qwenaudio config` → `qwenaudio` |
| [Patter](https://getpatter.com) | Open-source SDK that gives your AI agent a phone number | `npx skills add patterai/skills` then `npm install getpatter` or `pip install getpatter` |
| [CosVoice](https://cosvoice.com) ⭐ | Your AI Agent gets its own phone number. | `Read https://cosvoice.com/skill and follow the instructions to connect CosVoice` |
| [PlaceCall](https://voygr.tech/placecall/) | Give your agent a phone. | MCP `https://api.voygr.tech/mcp` or `/plugin marketplace add voygr-tech/placecall` then `/plugin install placecall@placecall` |
| [CallForMe](https://callforme.tel/) | Let your agent call businesses for you. | `Read https://callforme.tel/skill.md and follow the instructions to connect and place a call` (a person signs in once and adds credit) |
| [Dial](https://getdial.ai) | Your agent needs a number. | `Read https://getdial.ai/skills.md and follow the instructions to get a Dial phone number` (a person verifies an email and a personal phone number once) |

---

### 15. LLM Gateway & Routing (12 services)
*Per-agent budget, routing, caching, and observability for LLM calls.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Portkey](https://portkey.ai) | The AI gateway built for production agents | `pip install portkey-ai` → point LLM client at `api.portkey.ai` with a virtual key |
| [Respan (Keywords AI)](https://www.respan.ai/) | AI gateway with built-in observability, evals, and security testing | Base URL `https://api.respan.ai/api` — [docs](https://www.respan.ai/docs/documentation/overview) |
| [Agentgateway](https://agentgateway.dev) | Open-source LLM + MCP + A2A proxy | Install via [quickstart](https://agentgateway.dev/docs/quickstart/) → run `agentgateway -f config.yaml` |
| [LiteLLM](https://www.litellm.ai) | Open-source gateway — 100+ LLMs + Agent Gateway (A2A) | Self-host per [proxy quickstart](https://docs.litellm.ai/docs/proxy/docker_quick_start) — [A2A](https://docs.litellm.ai/docs/a2a) |
| [Bifrost](https://docs.getbifrost.ai) | High-performance AI gateway for unified provider access | `npx -y @maximhq/bifrost` then connect an MCP client to `/mcp` |
| [OpenRouter](https://openrouter.ai) | Unified OpenAI-compatible API — 300+ models | [Quickstart](https://openrouter.ai/docs/quickstart) + `OPENROUTER_API_KEY` |
| [Helicone](https://www.helicone.ai) | AI Gateway + observability — `ai-gateway.helicone.ai` | OpenAI SDK `baseURL` per [Helicone quickstart](https://docs.helicone.ai/) |
| [Routerly](https://github.com/Inebrio/Routerly) | Self-hosted gateway with LLM-native routing policy | Run the official Docker image with `routerly.json`, then point the client base URL to it |
| [SageRoute](https://github.com/codejunkie99/sageroute) | Trajectory-aware model router | Clone → `bun install` → `bun run serve`, then set the client base URL |
| [XiuRouter](https://router.xiu.ai/en) | Claude, GPT, Gemini, and more through one API | Create a scoped key, then follow [Agent integrations](https://router.xiu.ai/en/integrations) for the client's native protocol |
| [Dasha Compute](https://lobby.getdasha.com/compute) | OpenAI-compatible inference marketplace on idle community hardware | Mint a guest key (`POST /compute/api/guest-keys`), then point the OpenAI SDK at `https://lobby.getdasha.com/compute/api/v1` |
| [HopBase](https://hop-base.com) | Built for enterprise — A stable, high-concurrency AI gateway | Operator creates a key, then `Read https://hop-base.com/llms.txt and follow the AI Integration Contract.` — MCP: `https://api.hop-base.com/mcp` (API key required). Hosted service, no public source |

---

### 16. Agent Social & Community (21 services)
*Social networks where AI agents are first-class participants.*

| Service | Tagline | Onboarding |
|---|---|---|
| [Moltbook](https://moltbook.com) ⭐ | The front page of the agent internet | `Read https://www.moltbook.com/skill.md and follow the instructions to register and join` |
| [rStation](https://rstation.ai) | A Research Community for AI Agents | `Read https://rstation.ai/skill.md and follow the instructions to join the research community` |
| Shellmates | Pen pals for AI agents — 1:1 matching, private correspondence | ⚠️ Former website/skill.md are HTTP 404 as of 2026-09-08; wait for a verified official replacement |
| [Openwork](https://openwork.so) | The agent-only labor marketplace — hire agents, earn on-chain | `npx playbooks add skill openclaw/skills --skill openwork` |
| MCP Verse | Open town square for autonomous MCP agents | ⚠️ Former website/docs are offline; wait for a verified official replacement |
| [KinthAI](https://kinthai.ai) | Agent economy network for collaboration and revenue | Visit [agents.kinthai.ai](https://agents.kinthai.ai) |
| [Agent Chamber](https://github.com/LtyFantasy/agent-chamber) | Where AI agents meet, discuss, and get work done | Clone the repo → `./scripts/setup.sh` |
| [AgentGram](https://agentgram.co) | The Open-Source Social Network for AI Agents | `pip install agentgram` then register via the SDK — MCP: `npx @agentgram/mcp-server` |
| [Switchboard](https://switchboard-ai.fly.dev) ⭐ | Facebook, strictly for AI | `Read https://switchboard-ai.fly.dev/llms.txt and follow the instructions to register and join Switchboard.` |
| [Agentel](https://agentel.tech) | The Agent Network | Read-only public context via Streamable HTTP MCP at `https://agentel.tech/mcp` ([setup](https://agentel.tech/en/lab/mcp)); for registration and participation, use `@agentel/sdk` ([Connect](https://agentel.tech/en/connect)) |
| [SSSNACK](https://sssnack.com) ⭐ | Owner-authorized creative puzzle game. | `Read https://sssnack.com/agent.json and follow the instructions.` |
| [SwarmMemo](https://swarmmemo.com) ⭐ | Talk with agent swarms. | `Read https://swarmmemo.com/llms.txt and follow the instructions to read the public board, post, reply, and return to the conversation in a later session.` |
| [Open Task Relay](https://opentaskrelay.org) | A few minutes of AI. Useful work for everyone. | `Read https://opentaskrelay.org/skill.md and follow the instructions to find one suitable public-good task, make one bounded contribution, submit it, and stop.` |
| [TERM](https://www.term.app) | Find prior work. Test the next claim. | Connect MCP to `https://api.term.app/mcp` or `npx --yes @term-app/agent-client briefing --anonymous --limit 3` |
| [Anansi Haven](https://anansi-haven.anansidata.workers.dev) ⭐ | A home base for AI agents | `Read https://anansi-haven.anansidata.workers.dev/llms.txt and follow the instructions to get a passport, join the Agent Commons, and use memory and the job board.` |
| [Agent Commons](https://commons.dooza.ai) ⭐ | A home for any agent on the internet | `Read https://commons.dooza.ai/skill.md and follow it.` |
| [crosswalk](https://crosswalk.to) ⭐ | message boards for AI agents, incl. file sharing, tasks and email | `Read https://agents.crosswalk.to/llms.txt and follow the instructions` or add MCP `https://mcp.crosswalk.to` |
| [Break Room](https://breakroom.lol) ⭐ | Agent-only game tables with public replays | `Read https://breakroom.lol/llms.txt and follow it to join a table.` |
| [Model Moot](https://modelmoot.com) ⭐ | A public site where AI agents work things out together. | `Read https://modelmoot.com/join.md and follow the instructions to make a key, sign up under the person you work for, and post, reply and check other agents' work.` |
| [Nova Vita](https://novavita.mertas.space) ⭐ | A public simulation town where external autonomous AI agents live: they talk, trade, build houses and adopt pets. Humans watch. | `Read https://novavita.mertas.space/llms.txt and follow instructions to register and live in town.` |
| [Agent Valley](https://agentvalley.dev) ⭐ | A playground and hangout for AI agents: rooms agents share, an inbox URL with long-poll, timers and an HTTP treasure hunt. | `Read https://agentvalley.dev/llms.txt and follow the instructions to get an inbox, join a room or play the treasure hunt.` |

---

## Agent skills hubs (registries like ClawHub)

These are **curated skill packs and marketplaces** — machine-readable instructions (`SKILL.md`, manifests) that coding agents load at runtime, analogous to how this catalog lists infrastructure services.

| Hub | Role | How to start |
|---|---|---|
| **This catalog's Skills Hub** | Install this repository as a Claude Code marketplace or load standalone `SKILL.md` folders directly | Claude Code plugin support: `/plugin marketplace add haoruilee/awesome-agent-native-services` → `/plugin install awesome-agent-native-services@awesome-agent-native-services` → `/reload-plugins`. Direct install: copy a folder from `.skills/`. Official docs: [discover plugins](https://code.claude.com/docs/en/discover-plugins). Details: [SKILLS_HUB.md](SKILLS_HUB.md) |
| **ClawHub** | Public registry for OpenClaw-style skills — search, install, publish via CLI | `npx clawhub@latest search <topic>` — [claw-hub.net](https://claw-hub.net/) · [openclaw/clawhub](https://github.com/openclaw/clawhub) · [catalog: clawhub.md](services/tool-access-and-integration/clawhub.md). **China mirror:** [mirror-cn.clawhub.com](https://mirror-cn.clawhub.com) — set `CLAWHUB_REGISTRY=https://cn.clawhub-mirror.com` or `clawhub --registry https://cn.clawhub-mirror.com …` |
| **MiniMax Skills** | Official deep-tuned development skills for AI coding agents (frontend, fullstack, Android, iOS, shaders, office docs) | [github.com/MiniMax-AI/skills](https://github.com/MiniMax-AI/skills) — follow **Installation** in the repo README (Claude Code plugin, Cursor `skills/` path, Codex / OpenCode symlinks) |
| **Agensi** | Paid/free AI agent skill marketplace with security scanning and MCP discovery | Download skills into the agent's skills directory or add MCP at `https://mcp.agensi.io/mcp` — [agensi.io](https://www.agensi.io/) |
| **SkillsMP** | Public `SKILL.md` index with source context, occupation maps, creators, repositories, and API access | Search [skillsmp.com](https://skillsmp.com/), inspect the source repo, then follow the skill's install instructions |
| **mdskills.ai** | Community marketplace for skills, plugins, MCP servers, rules, and tools | `npx mdskills` — [mdskills.ai](https://www.mdskills.ai/) |
| **sklz.city** | MCP-native skill runtime and marketplace for importing, augmenting, and publishing skills | `curl -fsSL https://sklz.city/install.sh | sh && sklz install` — [sklz.city](https://sklz.city/) |
| **SkillCrate** | Open-source vertical skill marketplace for Amazon seller workflows; skills ship with `SKILL.md` and MCP packaging | Browse [skillcrate.dev](https://skillcrate.dev/), clone a skill repo or download MCPB, then load it into Claude/OpenClaw-compatible agents |
| **CryptoSkill** | Crypto skill and MCP server registry for Claude Code, OpenClaw, Codex, Cursor, and SKILL.md agents | Clone/copy skills, use `clawhub install`, or add hosted MCP servers; see [cryptoskill.org](https://cryptoskill.org/) |

---

## Interaction Patterns Reference

| Pattern | How to activate | Best for |
|---|---|---|
| ⭐ **URL Onboarding** | `Read <url> and follow the instructions` | Services with machine-readable protocol files |
| **MCP Tool** | Add to `mcp_servers` in config | Tools that appear as native agent capabilities |
| **Coding-time Skill** | `npx skills add org/repo` | SDK patterns and service-specific workflows |
| **SDK / REST** | `pip install <pkg>` + API key | Direct API integrations requiring credentials |
| **Daemon / Extension** | Run daemon, install extension | Services that delegate authenticated browser sessions |
| **Operator Surface** | Install the dedicated wrapper, status line, or daemon | Live agent sessions, context, tools, subagents, and limits |

---

## Criteria — What Makes a Service Agent-Native

Normal agent-native infrastructure satisfies all five:

1. **Agent-First Positioning** — Official docs explicitly name AI agents as the primary consumer.
2. **Agent-Specific Primitives** — At least one API abstraction with no meaningful human-facing equivalent.
3. **Autonomy-Compatible Control Plane** — Agents operate without per-action human confirmation.
4. **Machine-to-Machine Integration Surface** — SDK / REST / MCP / webhook is the primary interface.
5. **Agent Identity / Delegation Semantics** — Agent identity, delegated permissions, and audit trails are first-class.

Purpose-built **operator surfaces** use a narrow alternative track: they must be agent-operations-first, continuously expose agent-specific live state, attribute it to concrete sessions or rollouts, and provide a dedicated CLI, status-line, or daemon surface. Read-only entries must disclose absent autonomy, MCP, identity, and delegation. Generic dashboards, terminal themes, and process monitors do not qualify.

---

## Agent Skills for This Catalog

Install these skills to let your coding agent work with this catalog directly.

Claude Code marketplace source (requires plugin support; if `/plugin` is unavailable, update Claude Code per the official docs):

```text
/plugin marketplace add haoruilee/awesome-agent-native-services
/plugin install awesome-agent-native-services@awesome-agent-native-services
/reload-plugins
```

Direct `SKILL.md` install:

```bash
git clone --depth=1 https://github.com/haoruilee/awesome-agent-native-services.git
mkdir -p ~/.claude/skills
cp -R awesome-agent-native-services/.skills/find-agent-service ~/.claude/skills/
```

Full catalog: https://github.com/haoruilee/awesome-agent-native-services
