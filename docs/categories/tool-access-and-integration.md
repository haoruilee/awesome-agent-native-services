---
title: "Tool Access & Integration | Agent-Native Services"
collection_label: "Tool Access & Integration"
description: "Machine-native tools, MCP surfaces, delegated credentials, and execution gateways."
hero_image: "/assets/images/editorial-tools.webp"
hero_image_alt: "Slender brass instruments standing in a grooved stone block, with two tools lying before a dark slab."
image: "/assets/images/editorial-tools.webp"
permalink: /categories/tool-access-and-integration/
page_kind: collection
collection_number: "03"
service_count: 44
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

Calling an API is the easy half. The hard half is discovering a tool the agent was not hard-coded to know, holding the credential where the model cannot read it, and keeping one user's grants off another user's session. Generic integration products assumed a person would pick the app and click consent. This collection is for the layer that does that work inside an agent loop.

Some cards are one server for one system. The GitHub MCP Server, Framelink for Figma, and the MCP Toolbox for Databases are that shape. Others are registries and gateways that put many servers behind discovery or a single endpoint: Smithery, MCP Gateway, Obot, ToolHive, MCPJungle, MetaMCP, ContextForge, and MCPHub. Arcade, Composio, Nango, and Scalekit sit on tokens. Arcade's docs emphasize OAuth where secrets stay out of the model. Nango's dossier describes fetching a valid connection at runtime rather than pasting a token into the prompt. Snyk Agent Scan and Grey Ridge x402 Tools are about inspecting a server before an agent trusts it.

A local stdio server is simple to attach and means the process, and often the token, lives next to the client. A remote server moves that trust to a host and needs an authentication story. The current Model Context Protocol architecture describes stdio for local processes and Streamable HTTP for remote ones. A gateway can shrink the number of servers a client configures, and it becomes a place where every tool call can be seen or stopped. That is useful, and it is also a new operator.

If the protocol itself is unfamiliar, start with [Getting started with MCP servers](/guides/getting-started-with-mcp-servers/).

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/fainir/account-access" rel="noopener noreferrer">Account Access</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/account-access/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Connect once. Grant specific permissions. Let your existing AI agent do the routine work.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/account-access/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/account-access.md">Dossier ↗</a>
      <a href="https://github.com/fainir/account-access">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://upskill.coach" rel="noopener noreferrer">Agent Coach</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-coach/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Agent Coach: tested skills and a daily coach for AI agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-coach/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/agent-coach.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.agentik.cc" rel="noopener noreferrer">Agentik</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentik/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The tool gateway for your agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentik/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/agentik.md">Dossier ↗</a>
      <a href="https://github.com/agent-tool-router/agentik">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentnexus.app" rel="noopener noreferrer">Agent Nexus</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-nexus/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Autonomous discovery, verified health cards, and drift alerts for 730+ live MCP servers and agent tools.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-nexus/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/agent-nexus.md">Dossier ↗</a>
      <a href="https://github.com/Strategiumfinancepartner/AgentNexus">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://aident.ai" rel="noopener noreferrer">Aident Loadout</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/aident-loadout/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your agents real capabilities</p>
    <div class="service-card__actions">
      <a href="{{ '/services/aident-loadout/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/aident-loadout.md">Dossier ↗</a>
      <a href="https://github.com/Aident-AI/aident-skill">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://apianything.sh" rel="noopener noreferrer">API Anything</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/api-anything/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your agent an API for websites that don&#39;t have one.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/api-anything/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/api-anything.md">Dossier ↗</a>
      <a href="https://github.com/goodnight000/api-anything">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://apify.com" rel="noopener noreferrer">Apify MCP Server</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/apify-mcp-server/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">MCP server enabling AI agents to run Apify Actors and extract web data.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/apify-mcp-server/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/apify-mcp-server.md">Dossier ↗</a>
      <a href="https://github.com/apify/apify-mcp-server">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.arcade.dev" rel="noopener noreferrer">Arcade</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/arcade/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">MCP tools with managed OAuth — credentials stay out of the LLM.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/arcade/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/arcade.md">Dossier ↗</a>
      <a href="https://github.com/ArcadeAI/arcade-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.bitpont.com/" rel="noopener noreferrer">Bitpont workflow validation</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/bitpont/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Bitpont | Onchain Finance for Humans and AI Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/bitpont/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/bitpont.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://claw-hub.net/" rel="noopener noreferrer">ClawHub</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/clawhub/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Claw Hub: OpenClaw Skill Marketplace</p>
    <div class="service-card__actions">
      <a href="{{ '/services/clawhub/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/clawhub.md">Dossier ↗</a>
      <a href="https://github.com/openclaw/clawhub">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://clianything.cc" rel="noopener noreferrer">CLI-Anything</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cli-anything/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">CLI-Anything: Making ALL Software Agent-Native</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cli-anything/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/cli-anything.md">Dossier ↗</a>
      <a href="https://github.com/HKUDS/CLI-Anything">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://composio.dev" rel="noopener noreferrer">Composio</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/composio/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The tool platform built for agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/composio/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/composio.md">Dossier ↗</a>
      <a href="https://github.com/ComposioHQ/composio">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://ibm.github.io/mcp-context-forge/" rel="noopener noreferrer">ContextForge</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/contextforge/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">An open source registry and proxy that federates MCP, A2A, and REST/gRPC APIs with centralized governance, discovery, and observability. Optimizes Agent &amp; Tool calling, and supports plugins.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/contextforge/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/contextforge.md">Dossier ↗</a>
      <a href="https://github.com/IBM/mcp-context-forge">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.corpusiq.io" rel="noopener noreferrer">CorpusIQ</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/corpusiq/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Accelerate your business. All your tools in one place.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/corpusiq/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/corpusiq.md">Dossier ↗</a>
      <a href="https://github.com/CorpusIQ/corpusiq-docs">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://creativeclaw.co/" rel="noopener noreferrer">CreativeClaw</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/creativeclaw/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/creativeclaw/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/creativeclaw.md">Dossier ↗</a>
      <a href="https://github.com/CreativeClawCo/creative-claw-marketplace">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://fabloads.com/" rel="noopener noreferrer">Fablo</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/fablo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your whole ad team, in one chat.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/fablo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fablo.md">Dossier ↗</a>
      <a href="https://github.com/Fablo-Ads/fablo-marketplace">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://tools.fmf-x402.workers.dev" rel="noopener noreferrer">FMF Tools</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/fmf-tools/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Live-tested MCP servers and pay-per-call agent APIs (x402, MPP), re-tested daily.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/fmf-tools/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/fmf-tools.md">Dossier ↗</a>
      <a href="https://github.com/GeminiGeorge22/fmf-tools">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/wrong-nebula/forma" rel="noopener noreferrer">Forma</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/forma/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/forma/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/forma.md">Dossier ↗</a>
      <a href="https://github.com/wrong-nebula/forma">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.framelink.ai/" rel="noopener noreferrer">Framelink MCP for Figma</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/framelink-figma-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your coding agent access to your Figma data. Implement designs in any framework in one-shot.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/framelink-figma-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/framelink-figma-mcp.md">Dossier ↗</a>
      <a href="https://github.com/GLips/Figma-Context-MCP">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/github/github-mcp-server" rel="noopener noreferrer">GitHub MCP Server</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/github-mcp-server/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The GitHub MCP Server connects AI tools directly to GitHub&#39;s platform. This gives AI agents, assistants, and chatbots the ability to read repositories and code files, manage issues and PRs, analyze code, and automate workflows.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/github-mcp-server/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/github-mcp-server.md">Dossier ↗</a>
      <a href="https://github.com/github/github-mcp-server">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://x402-data-api.sigrunner.workers.dev/" rel="noopener noreferrer">Grey Ridge x402 Tools</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/greyridge-x402-tools/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Vet an MCP server before your agent trusts it.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/greyridge-x402-tools/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/greyridge-x402-tools.md">Dossier ↗</a>
      <a href="https://github.com/rezearcher/greyridge-x402-tools">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://hyperframes.heygen.com/" rel="noopener noreferrer">HyperFrames</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/hyperframes/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/hyperframes/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/hyperframes.md">Dossier ↗</a>
      <a href="https://github.com/heygen-com/hyperframes">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/oOo0oOo/lean-lsp-mcp" rel="noopener noreferrer">lean-lsp-mcp</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/lean-lsp-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Lean Theorem Prover MCP</p>
    <div class="service-card__actions">
      <a href="{{ '/services/lean-lsp-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/lean-lsp-mcp.md">Dossier ↗</a>
      <a href="https://github.com/oOo0oOo/lean-lsp-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://makersmcp.com" rel="noopener noreferrer">MakersMCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/makersmcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Free kits for makers. One MCP.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/makersmcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/makersmcp.md">Dossier ↗</a>
      <a href="https://github.com/MakersMCP/makersmcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://maraca.dev" rel="noopener noreferrer">Maraca</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/maraca/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Only Formally Verified Build System &amp; Registry for Rattle + AnTT</p>
    <div class="service-card__actions">
      <a href="{{ '/services/maraca/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/maraca.md">Dossier ↗</a>
      <a href="https://github.com/apenugon/maraca">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mcpgateway.com" rel="noopener noreferrer">MCP Gateway</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcpgateway/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The platform for production AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcpgateway/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/mcpgateway.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentic-community.github.io/mcp-gateway-registry/" rel="noopener noreferrer">MCP Gateway &amp; Registry</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcp-gateway-registry/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Unified Agent &amp; MCP Server Registry – Gateway for AI Development Tools</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcp-gateway-registry/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/mcp-gateway-registry.md">Dossier ↗</a>
      <a href="https://github.com/agentic-community/mcp-gateway-registry">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.mcphub.app" rel="noopener noreferrer">MCPHub</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcphub/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One gateway for all your MCP servers.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcphub/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/mcphub.md">Dossier ↗</a>
      <a href="https://github.com/samanhappy/mcphub">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.mcpjungle.com" rel="noopener noreferrer">MCPJungle</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcpjungle/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run all your MCP servers behind one endpoint</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcpjungle/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/mcpjungle.md">Dossier ↗</a>
      <a href="https://github.com/mcpjungle/MCPJungle">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mcp-toolbox.dev/" rel="noopener noreferrer">MCP Toolbox for Databases</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/google-mcp-toolbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">MCP Toolbox for Databases is an open source Model Context Protocol (MCP) server that connects your AI agents, IDEs, and applications directly to your enterprise databases.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/google-mcp-toolbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/google-mcp-toolbox.md">Dossier ↗</a>
      <a href="https://github.com/googleapis/mcp-toolbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.metamcp.com" rel="noopener noreferrer">MetaMCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/metamcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">MCP Aggregator, Orchestrator, Middleware, Gateway in one docker</p>
    <div class="service-card__actions">
      <a href="{{ '/services/metamcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/metamcp.md">Dossier ↗</a>
      <a href="https://github.com/metatool-ai/metamcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mobbin.com/mcp" rel="noopener noreferrer">Mobbin</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mobbin/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Design MCP Server for AI Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mobbin/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/mobbin.md">Dossier ↗</a>
      <a href="https://github.com/mobbin/skills">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://nango.dev" rel="noopener noreferrer">Nango</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/nango/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The OAuth and API credential layer for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/nango/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/nango.md">Dossier ↗</a>
      <a href="https://github.com/NangoHQ/nango">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://obot.ai" rel="noopener noreferrer">Obot</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/obot/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Complete MCP Platform — Hosting, Registry, Gateway, and Chat Client.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/obot/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/obot.md">Dossier ↗</a>
      <a href="https://github.com/obot-platform/obot">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://openchatcut.com" rel="noopener noreferrer">OpenChatCut</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/openchatcut/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source, local-first conversational AI video editor with a professional multi-track timeline, Agent Skills, MCP integration, and Remotion rendering.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/openchatcut/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/openchatcut.md">Dossier ↗</a>
      <a href="https://github.com/0xsline/OpenChatCut">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://rea.tools" rel="noopener noreferrer">REA (Reverse Engineer Anything)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/rea/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One MCP for reverse engineering across binaries, applications, and runtime behavior.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/rea/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/rea.md">Dossier ↗</a>
      <a href="https://github.com/morluto/rea">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://reelfinery.com/" rel="noopener noreferrer">Reelfinery</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/reelfinery/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One sentence in. A finished film out.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/reelfinery/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/reelfinery.md">Dossier ↗</a>
      <a href="https://github.com/lizhenhub/reelfinery-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.sandbase.ai" rel="noopener noreferrer">SandBase CLI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sandbase-cli/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI agent superpowers. One command. 2,000+ AI models.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sandbase-cli/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/sandbase-cli.md">Dossier ↗</a>
      <a href="https://github.com/sandbaseai/cli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.scalekit.com" rel="noopener noreferrer">Scalekit</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/scalekit/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Connect your agents to any tool. Authenticated, scoped, and logged.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/scalekit/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/scalekit.md">Dossier ↗</a>
      <a href="https://github.com/scalekit-inc/scalekit-sdk-python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://smithery.ai" rel="noopener noreferrer">Smithery</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/smithery/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Connect your agent to thousands of MCP tools and Agent Skills.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/smithery/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/smithery.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/snyk/agent-scan" rel="noopener noreferrer">Snyk Agent Scan</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/snyk-agent-scan/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Security scanner for AI agents, MCP servers and agent skills.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/snyk-agent-scan/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/snyk-agent-scan.md">Dossier ↗</a>
      <a href="https://github.com/snyk/agent-scan">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://stacklok.com/download/" rel="noopener noreferrer">ToolHive</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/toolhive/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run any MCP server securely, instantly, anywhere.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/toolhive/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/toolhive.md">Dossier ↗</a>
      <a href="https://github.com/stacklok/toolhive-studio">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://toolhouse.ai" rel="noopener noreferrer">Toolhouse</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/toolhouse/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Repetitive tasks, done for you, by AI workers.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/toolhouse/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/toolhouse.md">Dossier ↗</a>
      <a href="https://github.com/toolhouseai/toolhouse-sdk-python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://toolport.app" rel="noopener noreferrer">Toolport</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/toolport/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Every tool. One port.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/toolport/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/tool-access-and-integration/toolport.md">Dossier ↗</a>
      <a href="https://github.com/btsouth/toolport">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/browser-and-web-execution/' | relative_url }}"><small>Previous collection</small><strong>← Browser & Web Execution</strong></a>
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Next collection</small><strong>Oversight & Approval →</strong></a>
</nav>
