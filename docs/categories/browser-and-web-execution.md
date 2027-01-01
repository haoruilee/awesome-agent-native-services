---
title: "Browser & Web Execution | Agent-Native Services"
collection_label: "Browser & Web Execution"
description: "Browsers, web runtimes, and authenticated sessions built for autonomous navigation."
hero_image: "/assets/images/editorial-browser.webp"
hero_image_alt: "A square opening in a plaster wall crossed by a brass rod, with dark stone steps and a red cube."
image: "/assets/images/editorial-browser.webp"
permalink: /categories/browser-and-web-execution/
page_kind: collection
collection_number: "02"
service_count: 40
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

The web is a user interface. An agent that has to click, type, or read a page needs either a browser session it can open and close, or an extraction interface that returns text instead of a layout meant for a person. A headless library on a laptop is a script. The services here are the session, the engine, or the extraction API.

They split, and the split matters more than the shared word "browser." Browserbase, Steel, Anchor Browser, Hyperbrowser, Browser Use Cloud, Kernel, Notte, and Bright Data Agent Browser are hosted sessions, usually driven over CDP, Playwright, Puppeteer, or an MCP server. Cloudflare Browser Rendering pools headless Chrome on Cloudflare's network, including a Browser Run path in the Agents SDK. Lightpanda, Obscura, Moli, and Playwright MCP are engines or MCP servers you run or attach, Playwright MCP by exposing accessibility snapshots as tools. Firecrawl, Crawl4AI, Olostep, and Apify are closer to turning sites into model-ready data than to driving a live UI. Hronaut, bb-browser, ego lite, and OpenCLI care about a browser that already has login state.

A cloud session isolates the agent from the host and starts without the user's cookies. A local browser can reuse a real login and shares that machine's risk. Stealth, proxies, and CAPTCHA handling are vendor features aimed at sites that try to block automation. Whether they work on a given site is not something this catalog measures. Extraction APIs skip the click-path, and they also skip tasks that only exist as a button.

The comparison is [Browser infrastructure for agents compared](/guides/browser-infrastructure-for-agents/).

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentql.com" rel="noopener noreferrer">AgentQL</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentql/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Make the web AI‑ready.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentql/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/agentql.md">Dossier ↗</a>
      <a href="https://github.com/tinyfish-io/agentql">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.anchorbrowser.io" rel="noopener noreferrer">Anchor Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/anchor-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Secure Infrastructure for Computer Use Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/anchor-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/anchor-browser.md">Dossier ↗</a>
      <a href="https://github.com/anchorbrowser/AnchorBrowser-SDK-Python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://apify.com" rel="noopener noreferrer">Apify</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/apify/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Get real-time web data for your AI.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/apify/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/apify.md">Dossier ↗</a>
      <a href="https://github.com/apify">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/epiral/bb-browser" rel="noopener noreferrer">bb-browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/bb-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your browser is the API. No keys. No bots. No scrapers.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/bb-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/bb-browser.md">Dossier ↗</a>
      <a href="https://github.com/epiral/bb-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/szymdzum/browser-debugger-cli" rel="noopener noreferrer">bdg (Browser Debugger CLI)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/browser-debugger-cli/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI agent a real browser. And the DevTools to go with it.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/browser-debugger-cli/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browser-debugger-cli.md">Dossier ↗</a>
      <a href="https://github.com/szymdzum/browser-debugger-cli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://brightdata.com/ai/agent-browser" rel="noopener noreferrer">Bright Data Agent Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/bright-data-agent-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A cloud browser built for AI agents — with built-in website unlocking.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/bright-data-agent-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/bright-data-agent-browser.md">Dossier ↗</a>
      <a href="https://github.com/brightdata/ai-sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://browserbase.com" rel="noopener noreferrer">Browserbase</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/browserbase/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A web browser for AI agents &amp; applications.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/browserbase/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browserbase.md">Dossier ↗</a>
      <a href="https://github.com/browserbase">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://browsermcp.io/" rel="noopener noreferrer">Browser MCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/browser-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Browser MCP server for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/browser-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browser-mcp.md">Dossier ↗</a>
      <a href="https://github.com/BrowserMCP/mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://browser-use.com" rel="noopener noreferrer">Browser Use Cloud</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/browser-use-cloud/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">State-of-the-art AI browser automation with stealth browsers, CAPTCHA solving, residential proxies, and managed infrastructure.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/browser-use-cloud/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browser-use-cloud.md">Dossier ↗</a>
      <a href="https://github.com/browser-use/browser-use">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://gobrowz.com/" rel="noopener noreferrer">Browz</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/browz/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The most secure anti-detect browser, for you and your AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/browz/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/browz.md">Dossier ↗</a>
      <a href="https://github.com/GoBrowz/browz-agent-recipes">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/jo-inc/camofox-browser" rel="noopener noreferrer">CamoFox Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/camofox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Stealth headless browser for AI agents — bypass Cloudflare, bot detection, and anti-scraping.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/camofox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/camofox.md">Dossier ↗</a>
      <a href="https://github.com/jo-inc/camofox-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.cloudflare.com/products/browser-rendering/" rel="noopener noreferrer">Cloudflare Browser Rendering</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cloudflare-browser-rendering/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Headless browsers for AI agents (Cloudflare Workers).</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cloudflare-browser-rendering/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/cloudflare-browser-rendering.md">Dossier ↗</a>
      <a href="https://github.com/cloudflare/workers-sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://joenayer.github.io/computer-use-mini/" rel="noopener noreferrer">Computer Use Mini</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/computer-use-mini/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One ~8 MB Rust MCP server for controlling your real signed-in Chrome, desktop GUI, persistent PTY shells, and filesystem across Windows, Linux, and macOS.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/computer-use-mini/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/computer-use-mini.md">Dossier ↗</a>
      <a href="https://github.com/joenayer/computer-use-mini">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://crawl4ai.com" rel="noopener noreferrer">Crawl4AI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/crawl4ai/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">🚀🤖 Crawl4AI: Open-source LLM Friendly Web Crawler &amp; Scraper.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/crawl4ai/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/crawl4ai.md">Dossier ↗</a>
      <a href="https://github.com/unclecode/crawl4ai">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://diting.aginx.net/" rel="noopener noreferrer">Diting</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/diting/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The information engine built for agents. One Rust binary, zero Chromium, zero Docker. See, read, find, act, remember.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/diting/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/diting.md">Dossier ↗</a>
      <a href="https://github.com/yinnho/diting">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://lite.ego.app" rel="noopener noreferrer">ego lite</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/ego-lite/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The fastest browser for AI agents to run browser automation</p>
    <div class="service-card__actions">
      <a href="{{ '/services/ego-lite/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/ego-lite.md">Dossier ↗</a>
      <a href="https://github.com/citrolabs/ego-lite">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/kobima6813/emet-browser" rel="noopener noreferrer">emet-browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/emet-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source local browser for AI agents (Apache-2.0).</p>
    <div class="service-card__actions">
      <a href="{{ '/services/emet-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/emet-browser.md">Dossier ↗</a>
      <a href="https://github.com/kobima6813/emet-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://firecrawl.dev" rel="noopener noreferrer">Firecrawl</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/firecrawl/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Web Search, Scrape, Parse, Crawl, Map, Interact, Agent, Monitor, and structured data providers in Firecrawl Alexandria.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/firecrawl/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/firecrawl.md">Dossier ↗</a>
      <a href="https://github.com/firecrawl/firecrawl">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://full-selfbrowsing.com" rel="noopener noreferrer">FSB (Full Self Browsing)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/fsb/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">DOM-first AI browser automation for Chrome and MCP clients.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/fsb/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/fsb.md">Dossier ↗</a>
      <a href="https://github.com/fullselfbrowsing/FSB">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://gripui.com" rel="noopener noreferrer">Grip (gripui)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/grip/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your browser. Your logins. Your agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/grip/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/grip.md">Dossier ↗</a>
      <a href="https://github.com/DO-SAY-GO/gripui">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://hronaut.dev/" rel="noopener noreferrer">Hronaut</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/hronaut/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A browser your AI agent can come back to.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/hronaut/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/hronaut.md">Dossier ↗</a>
      <a href="https://github.com/hronaut/hronaut">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.hyperbrowser.ai" rel="noopener noreferrer">Hyperbrowser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/hyperbrowser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Hyperbrowser - Web Infra for AI Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/hyperbrowser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/hyperbrowser.md">Dossier ↗</a>
      <a href="https://github.com/hyperbrowserai/mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://masaka-ai.vercel.app/jet-browser/" rel="noopener noreferrer">Jet Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/jet-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Jet Browser — the browser runtime agents can carry.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/jet-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/jet-browser.md">Dossier ↗</a>
      <a href="https://github.com/masakaai/jet-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.kernel.sh/" rel="noopener noreferrer">Kernel</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kernel/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">you build agents. we give them the internet.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kernel/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/kernel.md">Dossier ↗</a>
      <a href="https://github.com/kernel/kernel-images">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://alexanderestrella.github.io/leantab/" rel="noopener noreferrer">LeanTab</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/leantab/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Let your AI agent use your real Chrome, as text instead of screenshots</p>
    <div class="service-card__actions">
      <a href="{{ '/services/leantab/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/leantab.md">Dossier ↗</a>
      <a href="https://github.com/AlexanderEstrella/leantab">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://lightpanda.io" rel="noopener noreferrer">Lightpanda</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/lightpanda/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The headless browser built from scratch for AI agents and automation.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/lightpanda/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/lightpanda.md">Dossier ↗</a>
      <a href="https://github.com/lightpanda-io/browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://browser.lexmount.com" rel="noopener noreferrer">Moli</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/moli/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Moli is a production-ready, structured-first browser engine for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/moli/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/moli.md">Dossier ↗</a>
      <a href="https://github.com/lexmount/moli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.notte.cc" rel="noopener noreferrer">Notte</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/notte/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Browser infrastructure that lets AI run on the internet at speed.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/notte/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/notte.md">Dossier ↗</a>
      <a href="https://github.com/nottelabs/notte">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://obscura.sh" rel="noopener noreferrer">Obscura</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/obscura/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The open-source headless browser for AI agents and web scraping.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/obscura/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/obscura.md">Dossier ↗</a>
      <a href="https://github.com/h4ckf0r0day/obscura">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.olostep.com" rel="noopener noreferrer">Olostep</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/olostep/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Transform websites into clean, LLM-ready data.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/olostep/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/olostep.md">Dossier ↗</a>
      <a href="https://github.com/olostep/olostep-mcp-server">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://opencli.info/" rel="noopener noreferrer">OpenCLI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/opencli/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Make any website, Electron App, or Local Tool your CLI.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/opencli/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/opencli.md">Dossier ↗</a>
      <a href="https://github.com/jackwener/opencli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://oyabrowser.com/" rel="noopener noreferrer">Oya Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/oya-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Oya completes one payer portal case. You keep the steps as code.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/oya-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/oya-browser.md">Dossier ↗</a>
      <a href="https://github.com/oya-browser/oya-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://playwright.dev/docs/getting-started-mcp" rel="noopener noreferrer">Playwright MCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/playwright-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A Model Context Protocol (MCP) server that provides browser automation capabilities using Playwright.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/playwright-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/playwright-mcp.md">Dossier ↗</a>
      <a href="https://github.com/microsoft/playwright-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.skyvern.com" rel="noopener noreferrer">Skyvern</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/skyvern/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AI agents to automate workflows on any website.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/skyvern/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/skyvern.md">Dossier ↗</a>
      <a href="https://github.com/Skyvern-AI/skyvern">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://staticbox.co" rel="noopener noreferrer">StaticBox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/staticbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A real browser for your AI agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/staticbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/staticbox.md">Dossier ↗</a>
      <a href="https://github.com/staticbox-co/staticbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/vibheksoni/stealth-browser-mcp" rel="noopener noreferrer">Stealth Browser MCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/stealth-browser-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Stealth browser automation for MCP-compatible AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/stealth-browser-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/stealth-browser-mcp.md">Dossier ↗</a>
      <a href="https://github.com/vibheksoni/stealth-browser-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://steel.dev" rel="noopener noreferrer">Steel</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/steel/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Browser Infrastructure for AI Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/steel/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/steel.md">Dossier ↗</a>
      <a href="https://github.com/steel-dev/steel-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.tinyfish.ai" rel="noopener noreferrer">TinyFish</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/tinyfish/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The web stack for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/tinyfish/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/tinyfish.md">Dossier ↗</a>
      <a href="https://github.com/tinyfish-io/tinyfish-cookbook">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/vercel-labs/agent-browser" rel="noopener noreferrer">Vercel Agent Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Browser automation CLI for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/agent-browser.md">Dossier ↗</a>
      <a href="https://github.com/vercel-labs/agent-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/unmodeled-tyler/vessel-browser" rel="noopener noreferrer">Vessel Browser</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/vessel-browser/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Built from the ground-up for agents, Vessel Browser is an open source AI browser for Linux/Windows that provides a durable state, MCP control, and BYOK with full autonomous browsing.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/vessel-browser/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/browser-and-web-execution/vessel-browser.md">Dossier ↗</a>
      <a href="https://github.com/unmodeled-tyler/vessel-browser">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/communication/' | relative_url }}"><small>Previous collection</small><strong>← Communication</strong></a>
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Next collection</small><strong>Tool Access & Integration →</strong></a>
</nav>
