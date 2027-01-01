# Browser & Web Execution Services

> Services that give AI agents a **remote, managed browser runtime** — so agents can navigate, interact with, and extract data from the web as an autonomous actor, without any human operating a browser on their behalf.

## Why This Category Exists

The web was designed for humans sitting in front of browsers. AI agents that need to take web actions — filling forms, clicking buttons, logging in to services, extracting dynamic content — require a fundamentally different substrate than a headless library bolted onto a developer's laptop. Agent-native browser services provide:

- **Remote, cloud-hosted browser sessions** that agents spin up and tear down programmatically
- **Session isolation** so thousands of agents can run parallel browser contexts without interference
- **Natural-language web action** interfaces that map agent intent directly to browser actions
- **Session recording** for debugging and audit without human observation

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [Browz](browz.md) | The most secure anti-detect browser, for you and your AI agents. | MCP over stdio (39 tools) and hosted Streamable HTTP, local REST (OpenAPI 3.1), CLI, SDKs, CDP; per-agent scoped keys | ✅ |
| [Grip](grip.md) | Your browser. Your logins. Your agent. | CLI, MCP over stdio, skill sheet; Chrome and Firefox on the user's machine | ✅ |
| [Oya Browser](oya-browser.md) | Oya completes one payer portal case. You keep the steps as code. | HTTP MCP · TypeScript and Python SDKs · CLI | ✅ |
| [Hronaut](hronaut.md) | A browser your AI agent can come back to. | Local Streamable HTTP MCP · persistent task workspaces · human takeover | ✅ |
| [Vercel Agent Browser](agent-browser.md) [![⭐](https://img.shields.io/github/stars/vercel-labs/agent-browser?style=social)](https://github.com/vercel-labs/agent-browser) | Browser automation CLI for AI agents | Rust CLI, Chrome for Testing, scriptable browser control | ⚠️ |
| [Browser MCP](browser-mcp.md) [![⭐](https://img.shields.io/github/stars/BrowserMCP/mcp?style=social)](https://github.com/BrowserMCP/mcp) | Browser MCP server for AI agents | Puppeteer MCP, accessibility-tree actions, optional vision | ✅ |
| [emet-browser](emet-browser.md) | Open-source local browser for AI agents (Apache-2.0) | Page maps with refs, structured actions, verdict for each step; local CLI, MCP over stdio | ✅ |
| [Browserbase](browserbase.md) | A web browser for AI agents & applications | REST, Playwright, Puppeteer, Selenium, CDP | ✅ |
| [Firecrawl](firecrawl.md) | Web Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and data providers in Firecrawl Alexandria | Hosted Keyless MCP (`https://mcp.firecrawl.dev/v2/mcp`), REST API, Python/Node SDKs, CLI, Skills | ✅ |
| [Bright Data Agent Browser](bright-data-agent-browser.md) | A cloud browser built for AI agents — with built-in website unlocking | REST API, AI SDK, MCP | ✅ |
| [bb-browser](bb-browser.md) | Your browser is the API — 103 commands across 36 platforms using your real login state | CLI, MCP server, HTTP daemon | ✅ |
| [OpenCLI](opencli.md) | Make any website, Electron app, or local tool your CLI — reuse Chrome login, structured output | CLI, Browser Bridge extension, npm `registry` export | ⚠️ |
| [Steel](steel.md) | Browser infrastructure for AI agents | Sessions API, Puppeteer/Playwright/Selenium connect, MCP | ✅ |
| [Notte](notte.md) | Browser infrastructure that lets AI run on the internet at speed | CDP sessions, web agents, vaults, notte-mcp | ✅ |
| [Skyvern](skyvern.md) [![⭐](https://img.shields.io/github/stars/Skyvern-AI/skyvern?style=social)](https://github.com/Skyvern-AI/skyvern) | AI agents to automate workflows on any website | Task API · Vision browser · 2FA/TOTP · Sessions · Structured extraction | ✅ |
| [Browser Use Cloud](browser-use-cloud.md) [![⭐](https://img.shields.io/github/stars/browser-use/browser-use?style=social)](https://github.com/browser-use/browser-use) | Managed stealth browsers, CAPTCHA, proxies — agent or CDP mode | `run()` NL tasks · Sessions · Profiles · Hosted MCP | ✅ |
| [Anchor Browser](anchor-browser.md) | The secure infrastructure for computer use agents | Web Action Cache · OmniConnect auth · MCP · SDKs | ✅ |
| [Hyperbrowser](hyperbrowser.md) [![⭐](https://img.shields.io/github/stars/hyperbrowserai/mcp?style=social)](https://github.com/hyperbrowserai/mcp) | Web infra for AI agents | Scrape/crawl/CUA tools · HyperAgent · MCP | ✅ |
| [AgentQL](agentql.md) [![⭐](https://img.shields.io/github/stars/tinyfish-io/agentql?style=social)](https://github.com/tinyfish-io/agentql) | Make the web AI-ready | AgentQL queries · Remote browser CDP · Browserless REST | ⚠️ |
| [Crawl4AI](crawl4ai.md) [![⭐](https://img.shields.io/github/stars/unclecode/crawl4ai?style=social)](https://github.com/unclecode/crawl4ai) | Open-source LLM-friendly web crawler & scraper | LLM-ready markdown · Extraction · Docker · MCP | ✅ |
| [Cloudflare Browser Rendering](cloudflare-browser-rendering.md) [![⭐](https://img.shields.io/github/stars/cloudflare/workers-sdk?style=social)](https://github.com/cloudflare/workers-sdk) | Headless Chrome on Cloudflare for AI-driven browsing | Workers bindings · Playwright/Puppeteer · Browser Run · Playwright MCP · REST | ✅ |
| [Olostep](olostep.md) [![⭐](https://img.shields.io/github/stars/olostep/olostep-mcp-server?style=social)](https://github.com/olostep/olostep-mcp-server) | Web data API for AI agents — scrape, search, crawl, batch | REST API · Official MCP · Remote `mcp.olostep.com` | ✅ |
| [Lightpanda](lightpanda.md) [![⭐](https://img.shields.io/github/stars/lightpanda-io/browser?style=social)](https://github.com/lightpanda-io/browser) | Headless browser built for AI agents and automation | CDP server · `fetch` CLI (HTML/markdown) · Built-in MCP (stdio) | ✅ |
| [Jet Browser](jet-browser.md) [![⭐](https://img.shields.io/github/stars/masakaai/jet-browser?style=social)](https://github.com/masakaai/jet-browser) | The browser runtime agents can carry | WPE WebKit · ordered JSONL · native input · DOM + PNG evidence · bounded MCP verifier | ✅ |
| [Playwright MCP](playwright-mcp.md) [![⭐](https://img.shields.io/github/stars/microsoft/playwright-mcp?style=social)](https://github.com/microsoft/playwright-mcp) | Playwright MCP server | MCP (stdio/HTTP), npm package, Docker image | ✅ |
| [Apify](apify.md) [![⭐](https://img.shields.io/github/stars/apify/crawlee?style=social)](https://github.com/apify/crawlee) | Real-time web data for AI — Actor marketplace & API | REST API v2, JS/Python clients, webhooks, schedules | ⚠️ |
| [Vessel Browser](vessel-browser.md) [![⭐](https://img.shields.io/github/stars/unmodeled-tyler/vessel-browser?style=social)](https://github.com/unmodeled-tyler/vessel-browser) | Built from the ground-up for agents — durable state, action undo, MCP control, BYOK | MCP (stdio), npm CLI, AppImage (Linux/Windows) | ✅ |
| [CamoFox Browser](camofox.md) [![⭐](https://img.shields.io/github/stars/jo-inc/camofox-browser?style=social)](https://github.com/jo-inc/camofox-browser) | Stealth headless browser for AI agents | CLI/server automation, browser profiles, screenshots/extraction | ⚠️ |
| [Computer Use Mini](computer-use-mini.md) [![⭐](https://img.shields.io/github/stars/joenayer/computer-use-mini?style=social)](https://github.com/joenayer/computer-use-mini) | Local ~8 MB Rust MCP server for signed-in Chrome, background desktop GUI, PTY shells, and files | Streamable HTTP MCP (21 tools), Chrome MV3 + CDP fallback, scoped capability URLs, local `audit.jsonl` | ✅ |
| [Moli](moli.md) [![⭐](https://img.shields.io/github/stars/lexmount/moli?style=social)](https://github.com/lexmount/moli) | Structured-first browser engine for AI agents | Rust CLI, stdio MCP, CDP, WebDriver Classic/BiDi, semantic-tree output | ✅ |
| [Kernel](kernel.md) [![⭐](https://img.shields.io/github/stars/kernel/kernel-images?style=social)](https://github.com/kernel/kernel-images) | you build agents. we give them the internet. | CLI, Playwright/CDP/computer-use, kernel-cli skill, hosted MCP, hosted unikernel browsers | ✅ |
| [Stealth Browser MCP](stealth-browser-mcp.md) [![⭐](https://img.shields.io/github/stars/vibheksoni/stealth-browser-mcp?style=social)](https://github.com/vibheksoni/stealth-browser-mcp) | Stealth browser automation for MCP-compatible AI agents | stdio/HTTP MCP, nodriver + CDP, dynamic hooks, in-repo skill | ✅ |
| [FSB (Full Self Browsing)](fsb.md) [![⭐](https://img.shields.io/github/stars/fullselfbrowsing/FSB?style=social)](https://github.com/fullselfbrowsing/FSB) | DOM-first AI browser automation for Chrome and MCP clients. | MCP (stdio + local Streamable HTTP), browser-extension bridge, `fsb` Agent Skill | ✅ |
| [ego lite](ego-lite.md) [![⭐](https://img.shields.io/github/stars/citrolabs/ego-lite?style=social)](https://github.com/citrolabs/ego-lite) | The fastest browser for AI agents to run browser automation | Local desktop browser (macOS + Windows), `ego-browser` Agent Skill + CLI, per-agent Spaces | ✅ |
| [Obscura](obscura.md) [![⭐](https://img.shields.io/github/stars/h4ckf0r0day/obscura?style=social)](https://github.com/h4ckf0r0day/obscura) | Rust headless browser built for AI agents | Built-in MCP (stdio/HTTP) · CDP server · `fetch` CLI · Rust crate | ✅ |
| [Diting](diting.md) [![⭐](https://img.shields.io/github/stars/yinnho/diting?style=social)](https://github.com/yinnho/diting) | The information engine built for agents. One Rust binary, zero Chromium, zero Docker. | HTTP API · built-in 15-tool stdio MCP · Firecrawl-compatible scrape/search/map · CDP · WebMCP · zero-token Flows | ✅ |
| [bdg (Browser Debugger CLI)](browser-debugger-cli.md) [![⭐](https://img.shields.io/github/stars/szymdzum/browser-debugger-cli?style=social)](https://github.com/szymdzum/browser-debugger-cli) | Chrome DevTools as shell commands for coding agents | Structured CLI (`--json`) · raw CDP · agent skill | ❌ |
| [TinyFish](tinyfish.md) [![⭐](https://img.shields.io/github/stars/tinyfish-io/tinyfish-cookbook?style=social)](https://github.com/tinyfish-io/tinyfish-cookbook) | The web stack for AI agents. | Remote MCP (OAuth) · REST + OpenAPI · Python and TypeScript SDKs · CLI · Agent Skills | ✅ |
| [StaticBox](staticbox.md) [![⭐](https://img.shields.io/github/stars/staticbox-co/staticbox?style=social)](https://github.com/staticbox-co/staticbox) | A real browser for your AI agent. | Streamable HTTP MCP (OAuth) · REST · CDP tickets for Playwright and Puppeteer · Agent Skills | ✅ |
| [LeanTab](leantab.md) | Let your AI agent use your real Chrome, as text instead of screenshots | MCP over stdio, Chrome extension in the user's own Chrome; URL Onboarding ⚠️ (one-time install and pairing) | ✅ |



---

## Criteria Reminder

To qualify for this category, a service must:

1. Provide **cloud-hosted browser or web-extraction sessions** that agents control via API.
2. Support **programmatic session lifecycle** — create, use, and destroy without human browser setup.
3. Return **agent-consumable output** — structured data, clean markdown, or action confirmations, not raw HTML for human reading.
4. Scale to **parallel agent sessions** — not a single shared browser instance.
