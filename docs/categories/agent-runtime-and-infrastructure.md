---
title: "Agent Runtime & Infrastructure | Agent-Native Services"
collection_label: "Agent Runtime & Infrastructure"
description: "Deployment substrates, isolation, identity, secrets, gateways, and production agent operations."
hero_image: "/assets/images/editorial-runtime.webp"
hero_image_alt: "Tiered beige stone platforms and matte-black pillars linked by thin gold rods."
image: "/assets/images/editorial-runtime.webp"
permalink: /categories/agent-runtime-and-infrastructure/
page_kind: collection
collection_number: "06"
service_count: 66
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

Running one agent in a notebook hides the problems that show up when the agent has to keep a session, a secret, and an identity across restarts. This is the wide collection. It holds deployment substrates, workload identity, computers an agent can use, and a few local tools that change how an agent reads a repository. The shared test is that the agent operates the surface. A visual product for a person to assemble an agent belongs in the excluded builder list, not here.

Amazon Bedrock AgentCore, the Cloudflare Agents SDK, Letta, Modal, Agentuity, and the Gemini Enterprise Agent Platform are deployment platforms, each with its own session model. Aembit and Infisical Agent Sentinel are about identity and secrets for workloads that happen to be agents. Cua, Scrapybara, Cyberdesk, Auten, and Cloudflare Computer are closer to a machine or a screen. db9, Cohesivity, and Vectoree are data or backend surfaces aimed at agents. Serena and cx are local code navigation. Read the dossier before assuming a runtime includes a sandbox, a browser, or a wallet. Those have their own collections.

A full platform shortens the path to a running agent and also chooses how sessions, secrets, and logs work. A narrow primitive is easier to replace and leaves the loop to you. Local tools avoid a hosted session and exist only on the machine where the agent runs. The admission test for any of them is the same five criteria, or the narrow operator-surface track when the product is a live view of agent state rather than a place the agent runs.

That test is spelled out in [What makes a service agent-native](/guides/what-makes-a-service-agent-native/).

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/openclaw/acpx" rel="noopener noreferrer">acpx</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/acpx/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Headless CLI client for stateful Agent Client Protocol (ACP) sessions — so AI agents and orchestrators can talk to coding agents over a structured protocol instead of PTY scraping.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/acpx/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/acpx.md">Dossier ↗</a>
      <a href="https://github.com/openclaw/acpx">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://aembit.io" rel="noopener noreferrer">Aembit</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/aembit/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Secretless workload identity and access management for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/aembit/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/aembit.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/AgentAnycast/agentanycast" rel="noopener noreferrer">AgentAnycast</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentanycast/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Connect AI agents across any network. No public IP required.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentanycast/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/agentanycast.md">Dossier ↗</a>
      <a href="https://github.com/AgentAnycast/agentanycast">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentexecutor.io" rel="noopener noreferrer">Agent Executor (AX)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/google-ax/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">An open source distributed agent runtime</p>
    <div class="service-card__actions">
      <a href="{{ '/services/google-ax/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/google-ax.md">Dossier ↗</a>
      <a href="https://github.com/google/ax">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.fiserv.com/en/lp/agentos-by-fiserv.html" rel="noopener noreferrer">agentOS by Fiserv</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/fiserv-agentos/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A governed operating layer that enables financial institutions to deploy AI agents safely and securely.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/fiserv-agentos/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/fiserv-agentos.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentrider.fly.dev" rel="noopener noreferrer">Agent Rider</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-rider/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Stop making your agents re-prove themselves every time.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-rider/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/agent-rider.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://ate.dev" rel="noopener noreferrer">Agent Substrate</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-substrate/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A performant, high density runtime environment for large scale agent deployments.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-substrate/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/agent-substrate.md">Dossier ↗</a>
      <a href="https://github.com/agent-substrate/substrate">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentuity.com" rel="noopener noreferrer">Agentuity</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentuity/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Full-Stack Platform for AI Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentuity/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/agentuity.md">Dossier ↗</a>
      <a href="https://github.com/agentuity/sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://aws.amazon.com/bedrock/agentcore/" rel="noopener noreferrer">Amazon Bedrock AgentCore</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/amazon-bedrock-agentcore/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Purpose-built for deploying and scaling dynamic AI agents and tools.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/amazon-bedrock-agentcore/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/amazon-bedrock-agentcore.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://aport.io" rel="noopener noreferrer">APort Agent Guardrails</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/aport-agent-guardrails/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Deterministic pre-action authorization for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/aport-agent-guardrails/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/aport-agent-guardrails.md">Dossier ↗</a>
      <a href="https://github.com/aporthq/aport-agent-guardrails">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://atxp.ai" rel="noopener noreferrer">ATXP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/atxp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI agent a wallet, email, phone number, and instant access to paid MCP tools.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/atxp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/atxp.md">Dossier ↗</a>
      <a href="https://github.com/atxp-dev/atxp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://auten.ai" rel="noopener noreferrer">Auten</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/auten/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI agent hands. It clicks, types and sees your screen.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/auten/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/auten.md">Dossier ↗</a>
      <a href="https://github.com/auten-ai/auten-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://b3iq.org/platform" rel="noopener noreferrer">B3IQ Platform</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/b3iq/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run agents faster. Each in its own VM.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/b3iq/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/b3iq.md">Dossier ↗</a>
      <a href="https://github.com/b3-fun/b3iq-skills">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://box.simular.ai" rel="noopener noreferrer">box by Simular</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/simular-box/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your agents a computer.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/simular-box/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/simular-box.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://boxd.sh" rel="noopener noreferrer">boxd</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/boxd/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Composable computers for Devs and Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/boxd/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/boxd.md">Dossier ↗</a>
      <a href="https://github.com/boxd-sh/sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/ChromeDevTools/chrome-devtools-mcp" rel="noopener noreferrer">Chrome DevTools MCP</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/chrome-devtools-mcp/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">chrome-devtools-mcp lets your coding agent (such as Gemini, Claude, Cursor or Copilot) control and inspect a live Chrome browser.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/chrome-devtools-mcp/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/chrome-devtools-mcp.md">Dossier ↗</a>
      <a href="https://github.com/ChromeDevTools/chrome-devtools-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.anthropic.com/en/api/overview" rel="noopener noreferrer">Claude Managed Agents</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/claude-managed-agents/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Claude API is a RESTful API at https://api.anthropic.com that provides programmatic access to Claude models and Claude Managed Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/claude-managed-agents/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/claude-managed-agents.md">Dossier ↗</a>
      <a href="https://github.com/anthropics/anthropic-sdk-python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/louislva/claude-peers-mcp" rel="noopener noreferrer">Claude Peers (claude-peers-mcp)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/claude-peers/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Allow all your Claude Codes to message each other ad-hoc!</p>
    <div class="service-card__actions">
      <a href="{{ '/services/claude-peers/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/claude-peers.md">Dossier ↗</a>
      <a href="https://github.com/louislva/claude-peers-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://developers.cloudflare.com/agents/" rel="noopener noreferrer">Cloudflare Agents SDK</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cloudflare-agents-sdk/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Build and host durable AI agents on Cloudflare&#39;s global network.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cloudflare-agents-sdk/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cloudflare-agents-sdk.md">Dossier ↗</a>
      <a href="https://github.com/cloudflare/agents">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/cloudflare/computer" rel="noopener noreferrer">Cloudflare Computer</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cloudflare-computer/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your agent a computer 👾</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cloudflare-computer/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cloudflare-computer.md">Dossier ↗</a>
      <a href="https://github.com/cloudflare/computer">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/openai/codex-plugin-cc" rel="noopener noreferrer">Codex plugin for Claude Code (codex-plugin-cc)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/codex-plugin-cc/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Use Codex from inside Claude Code for code reviews or to delegate tasks to Codex.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/codex-plugin-cc/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/codex-plugin-cc.md">Dossier ↗</a>
      <a href="https://github.com/openai/codex-plugin-cc">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://cohesivity.ai" rel="noopener noreferrer">Cohesivity</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cohesivity/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">backend infra your agents can actually use.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cohesivity/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cohesivity.md">Dossier ↗</a>
      <a href="https://github.com/cohesivity-org/cohesivity-plugin">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://cua.ai" rel="noopener noreferrer">Cua</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cua/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Scale computer fleets for every agent</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cua/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cua.md">Dossier ↗</a>
      <a href="https://github.com/trycua/cua">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/ind-igo/cx" rel="noopener noreferrer">cx</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cx/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Semantic code navigation for AI agents — file overviews, symbol search, definitions, and references — without running a language server.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cx/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cx.md">Dossier ↗</a>
      <a href="https://github.com/ind-igo/cx">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.cyberdesk.io" rel="noopener noreferrer">Cyberdesk</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cyberdesk/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open source virtual desktops for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cyberdesk/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/cyberdesk.md">Dossier ↗</a>
      <a href="https://github.com/cyberdesk-hq/cyberdesk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://db9.ai" rel="noopener noreferrer">db9</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/db9/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Postgres but for agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/db9/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/db9.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://deed.page" rel="noopener noreferrer">deed.page</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/deed-page/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Permanent static hosting for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/deed-page/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/deed-page.md">Dossier ↗</a>
      <a href="https://github.com/f-o-x11/deed-page-skill">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://e2b.dev" rel="noopener noreferrer">E2B Desktop</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/e2b-desktop/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Build AI agents that see, understand, and control virtual Linux desktops using E2B Desktop sandboxes.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/e2b-desktop/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/e2b-desktop.md">Dossier ↗</a>
      <a href="https://github.com/e2b-dev/desktop">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/Protremix/erius-phone-mcp" rel="noopener noreferrer">ERIUS PHONE</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/erius-phone/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI agent its own Android phone.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/erius-phone/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/erius-phone.md">Dossier ↗</a>
      <a href="https://github.com/Protremix/erius-phone-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale" rel="noopener noreferrer">Gemini Enterprise Agent Platform (formerly Vertex AI Agent Engine)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/vertex-ai-agent-engine/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Scale your agents&quot; — Gemini Enterprise Agent Platform</p>
    <div class="service-card__actions">
      <a href="{{ '/services/vertex-ai-agent-engine/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/vertex-ai-agent-engine.md">Dossier ↗</a>
      <a href="https://github.com/googleapis/python-aiplatform">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://gpyou.ai/computers" rel="noopener noreferrer">GPYou Agent Computers</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/gpyou-agent-computers/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A Linux desktop for your agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/gpyou-agent-computers/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/gpyou-agent-computers.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://holm.computer" rel="noopener noreferrer">Holm</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/holm/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Isolated desktops for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/holm/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/holm.md">Dossier ↗</a>
      <a href="https://github.com/holm-inc/holm">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://infisical.com" rel="noopener noreferrer">Infisical Agent Sentinel</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/infisical-agent-sentinel/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Secrets and credential governance for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/infisical-agent-sentinel/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/infisical-agent-sentinel.md">Dossier ↗</a>
      <a href="https://github.com/Infisical/infisical">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://thelanternworks.com" rel="noopener noreferrer">Lantern Works</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/lantern-works/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">GPU price comparison for agents, refreshed regularly, with each price&#39;s age shown.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/lantern-works/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/lantern-works.md">Dossier ↗</a>
      <a href="https://github.com/connormatthewdouglas/agent-work-stack-deals">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://ztxtech.github.io/layer-guard/" rel="noopener noreferrer">Layer Guard</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/layer-guard/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The test passed. Why is it in src/?</p>
    <div class="service-card__actions">
      <a href="{{ '/services/layer-guard/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/layer-guard.md">Dossier ↗</a>
      <a href="https://github.com/ztxtech/layer-guard">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://letta.com" rel="noopener noreferrer">Letta</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/letta/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The fastest way to bring stateful agents to production.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/letta/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/letta.md">Dossier ↗</a>
      <a href="https://github.com/letta-ai/letta">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://limrun.com" rel="noopener noreferrer">Limrun</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/limrun/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Unlock cloud agents for mobile dev teams</p>
    <div class="service-card__actions">
      <a href="{{ '/services/limrun/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/limrun.md">Dossier ↗</a>
      <a href="https://github.com/limrun-inc">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://lusor.ai" rel="noopener noreferrer">Lusor</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/lusor/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Mobile infrastructure for AI agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/lusor/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/lusor.md">Dossier ↗</a>
      <a href="https://github.com/lusor-ai/lusor">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mandala.computer" rel="noopener noreferrer">Mandala Computer</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mandala-computer/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Computers for AI Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mandala-computer/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mandala-computer.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://marioradar.com" rel="noopener noreferrer">Mario Radar</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mario-radar/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Mario Radar: security alerts for the tools your code depends on</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mario-radar/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mario-radar.md">Dossier ↗</a>
      <a href="https://github.com/SimplibotAI/mario-plugin">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/longint2/mcp-redact" rel="noopener noreferrer">mcp-redact</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcp-redact/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Local, zero-upload MCP server for reversible PII &amp; secret redaction.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcp-redact/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mcp-redact.md">Dossier ↗</a>
      <a href="https://github.com/longint2/mcp-redact">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mobilebox.dev" rel="noopener noreferrer">Mobilebox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mobilebox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Mobile sandboxes for your AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mobilebox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mobilebox.md">Dossier ↗</a>
      <a href="https://github.com/mobilebox-dev/mobilebox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mobilenext.ai" rel="noopener noreferrer">Mobile Next</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mobile-next/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Real iOS and Android devices for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mobile-next/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mobile-next.md">Dossier ↗</a>
      <a href="https://github.com/mobile-next/mobile-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://mobilerun.ai" rel="noopener noreferrer">Mobilerun</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mobilerun/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI Agent a phone.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mobilerun/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/mobilerun.md">Dossier ↗</a>
      <a href="https://github.com/droidrun/mobilerun">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://modal.com" rel="noopener noreferrer">Modal</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/modal/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AI infrastructure that developers love.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/modal/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/modal.md">Dossier ↗</a>
      <a href="https://github.com/modal-labs/modal-client">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://multica.ai" rel="noopener noreferrer">Multica</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/multica/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AI-native project management — like Linear, but with AI agents as first-class team members.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/multica/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/multica.md">Dossier ↗</a>
      <a href="https://github.com/multica-ai/multica">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.omnara.com" rel="noopener noreferrer">Omnara</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/omnara/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The open-source managed agent platform for running AI agents in production. It is the Apache-2.0 alternative to Claude Managed Agents and OpenAI&#39;s Agents API.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/omnara/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/omnara.md">Dossier ↗</a>
      <a href="https://github.com/omnara-ai/omnara">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://onecli.sh" rel="noopener noreferrer">OneCLI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/onecli/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">OneCLI is a credential vault and gateway for AI agents that run in sandboxes. Agents get exactly the access their job needs, and never see a secret.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/onecli/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/onecli.md">Dossier ↗</a>
      <a href="https://github.com/onecli/onecli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://openai.com/index/open-source-codex-orchestration-symphony/" rel="noopener noreferrer">OpenAI Symphony</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/openai-symphony/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Symphony turns project work into isolated, autonomous implementation runs, allowing teams to manage work instead of supervising coding agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/openai-symphony/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/openai-symphony.md">Dossier ↗</a>
      <a href="https://github.com/openai/symphony">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.orgo.ai" rel="noopener noreferrer">Orgo</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/orgo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Computers for Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/orgo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/orgo.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://pc.place" rel="noopener noreferrer">PC Place</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pc-place/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A full cloud PC for your AI agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pc-place/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/pc-place.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://phonebox.dev" rel="noopener noreferrer">Phonebox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/phonebox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The agent-first cloud phone: cloud Android phones that AI agents can see and control, billed per second.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/phonebox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/phonebox.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://phone-harness.com" rel="noopener noreferrer">Phone Harness</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/phone-harness/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Let your agent use your phone.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/phone-harness/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/phone-harness.md">Dossier ↗</a>
      <a href="https://github.com/phone-harness/phone-harness">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.phoneuse.com" rel="noopener noreferrer">PhoneUse</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/phoneuse/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your agent now has a phone.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/phoneuse/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/phoneuse.md">Dossier ↗</a>
      <a href="https://github.com/phoneuse-official/phoneuse">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/polos-dev/polos" rel="noopener noreferrer">Polos</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/polos/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The open-source runtime for AI agents. Sandboxed execution with built-in tools, human-in-the-loop approvals, Slack integration, and durable workflows with automatic retries and prompt caching. You write the agent. Polos handles the infrastructure.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/polos/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/polos.md">Dossier ↗</a>
      <a href="https://github.com/polos-dev/polos">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://revyl.com" rel="noopener noreferrer">Revyl</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/revyl/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Verification infrastructure for cloud agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/revyl/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/revyl.md">Dossier ↗</a>
      <a href="https://github.com/RevylAI/revyl-cli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/sandbaseai/sandbase-harness" rel="noopener noreferrer">SandBase Harness</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sandbase-harness/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A local-first runtime for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sandbase-harness/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/sandbase-harness.md">Dossier ↗</a>
      <a href="https://github.com/sandbaseai/sandbase-harness">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://scrapybara.com" rel="noopener noreferrer">Scrapybara</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/scrapybara/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A COMPUTER FOR YOUR AI.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/scrapybara/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/scrapybara.md">Dossier ↗</a>
      <a href="https://github.com/Scrapybara/scrapybara-python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://screenbox.dev" rel="noopener noreferrer">Screenbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/screenbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Real desktops for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/screenbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/screenbox.md">Dossier ↗</a>
      <a href="https://github.com/dklymentiev/screenbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://scrutifai.com" rel="noopener noreferrer">ScrutifAI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/scrutifai/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your AI a team and computers</p>
    <div class="service-card__actions">
      <a href="{{ '/services/scrutifai/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/scrutifai.md">Dossier ↗</a>
      <a href="https://github.com/scrutifai/scrutifai">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://oraios.github.io/serena/" rel="noopener noreferrer">Serena</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/serena/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Serena is the IDE for your coding agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/serena/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/serena.md">Dossier ↗</a>
      <a href="https://github.com/oraios/serena">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.testmuai.com/embody/" rel="noopener noreferrer">TestMu Embody</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/testmu-embody/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give Every Agent a Body</p>
    <div class="service-card__actions">
      <a href="{{ '/services/testmu-embody/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/testmu-embody.md">Dossier ↗</a>
      <a href="https://github.com/LambdaTest/embody">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://thelastapi.dev" rel="noopener noreferrer">thelastapi</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/thelastapi/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One API for everything your business runs on.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/thelastapi/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/thelastapi.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/nirholas/three.ws" rel="noopener noreferrer">three.ws</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/three-ws/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The 3D Agent Layer of the Internet</p>
    <div class="service-card__actions">
      <a href="{{ '/services/three-ws/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/three-ws.md">Dossier ↗</a>
      <a href="https://github.com/nirholas/three.ws">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://uta-trust-api.eddyflores100.workers.dev" rel="noopener noreferrer">UTA Trust API</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/uta-trust-api/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The USB-C of agent trust.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/uta-trust-api/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/uta-trust-api.md">Dossier ↗</a>
      <a href="https://github.com/alicelabs-llc/universal-trust-adapter">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://vectoree.ai" rel="noopener noreferrer">Vectoree</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/vectoree/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give your coding agent a backend.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/vectoree/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/vectoree.md">Dossier ↗</a>
      <a href="https://github.com/VectoreeAI/vectoree-skills">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Previous collection</small><strong>← Commerce & Payments</strong></a>
  <a href="{{ '/categories/agent-harnesses-and-control-planes/' | relative_url }}"><small>Next collection</small><strong>Agent Harnesses & Operator Surfaces →</strong></a>
</nav>
