---
title: "Agent Harnesses & Operator Surfaces | Agent-Native Services"
collection_label: "Agent Harnesses & Operator Surfaces"
description: "Harnesses, control planes, and purpose-built operator surfaces for capable agents."
hero_image: "/assets/images/editorial-harness.webp"
hero_image_alt: "A charcoal block strapped in a brushed-brass frame with handle-like rods."
image: "/assets/images/editorial-harness.webp"
permalink: /categories/agent-harnesses-and-control-planes/
page_kind: collection
collection_number: "07"
service_count: 22
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

A capable agent still loses the plot across turns: the objective, the last checkpoint, which worktree it was in, how much context is left. A harness is the layer wrapped around that agent. It is not the model, and it is not a general cloud for arbitrary code. The category notes keep two tracks separate because they fail in different ways.

Harness and control-plane entries such as LoopX, LongHorizon-Harness, Ruflo, Reef, and oh-my-codex take responsibility for work that spans turns, roles, or machines. Operator surfaces such as Claude HUD and the two distinct Codex HUD projects exist to show live agent state: session identity, tools, permissions, context pressure. They qualify only when they interpret that agent-specific state and attribute it to a session. A theme that redraws ordinary CPU numbers does not. The contribution guide says this exception does not admit a human product that later added an agent tab.

The practical confusion is installing a status line and believing you have an approval gate. A control plane should still know what the agent was trying to do after a crash. An operator surface should say when it can only observe. Enforcement of a dangerous action is the oversight collection. Isolated execution of generated code is the sandbox collection. A harness can sit beside both. It does not replace them.

The operator-surface exception is part of [What makes a service agent-native](/guides/what-makes-a-service-agent-native/).

</div>

<div class="service-grid">
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://5dive.ai" rel="noopener noreferrer">5dive</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/5dive/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run a company of AI agents on a server you own.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/5dive/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/5dive.md">Dossier ↗</a>
      <a href="https://github.com/5dive-ai/5dive">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://vostride.com/" rel="noopener noreferrer">Agent QA</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-qa/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The self-improving QA agent for software teams.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-qa/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/agent-qa.md">Dossier ↗</a>
      <a href="https://github.com/vostride/agent-qa">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://alook.ai" rel="noopener noreferrer">Alook</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/alook/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Multiplayer team and community chat workspace where humans collaborate with local AI coding agents in shared rooms.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/alook/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/alook.md">Dossier ↗</a>
      <a href="https://github.com/alookai/alook">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/jarrodwatts/claude-hud" rel="noopener noreferrer">Claude HUD</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/claude-hud/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A Claude Code plugin that shows what&#39;s happening</p>
    <div class="service-card__actions">
      <a href="{{ '/services/claude-hud/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/claude-hud.md">Dossier ↗</a>
      <a href="https://github.com/jarrodwatts/claude-hud">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://codenomad.neuralnomadsai.org/" rel="noopener noreferrer">CodeNomad</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/codenomad/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">OpenCode gives you the engine. CodeNomad gives you the workspace.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/codenomad/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codenomad.md">Dossier ↗</a>
      <a href="https://github.com/NeuralNomadsAI/CodeNomad">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/anhannin/codex-hud" rel="noopener noreferrer">Codex HUD (anhannin)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/codex-hud-anhannin/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Codex HUD is an open-source status line HUD for Codex CLI, rendering Claude-HUD style usage and session status directly in the terminal.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/codex-hud-anhannin/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codex-hud-anhannin.md">Dossier ↗</a>
      <a href="https://github.com/anhannin/codex-hud">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/fwyc0573/codex-hud" rel="noopener noreferrer">Codex HUD (fwyc0573)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/codex-hud-fwyc0573/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Real-time statusline HUD for OpenAI Codex CLI. Lightweight, zero-config, works inside tmux.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/codex-hud-fwyc0573/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/codex-hud-fwyc0573.md">Dossier ↗</a>
      <a href="https://github.com/fwyc0573/codex-hud">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://louis-cfm.github.io/coucou/" rel="noopener noreferrer">Coucou</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/coucou/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A tiny friend that lives in your Mac&#39;s notch — or at the top of your screen on Windows and Linux — and keeps an eye on your AI coding agent sessions. And now on your phone too: iPhone and Android.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/coucou/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/coucou.md">Dossier ↗</a>
      <a href="https://github.com/Louis-CFM/coucou">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://deepseek.com/harness" rel="noopener noreferrer">DeepSeek Harness (dsh)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/deepseek-harness/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Everything is a Plugin.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/deepseek-harness/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/deepseek-harness.md">Dossier ↗</a>
      <a href="https://github.com/deepseek-ai/deepseek-harness">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://kwant.si" rel="noopener noreferrer">kwant</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kwant/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your own team of AI bots in one self-hosted binary: spaces, every account you have, handoffs, approvals and routines. Open-source, self-hosted alternative to Grok Bot, Claude Duet and OpenAI dots.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kwant/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/kwant.md">Dossier ↗</a>
      <a href="https://github.com/alexsergivan/kwant">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://lh-harness.pages.dev" rel="noopener noreferrer">LongHorizon-Harness</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/longhorizon-harness/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Plan → act → verify → checkpoint or recover → repeat — until the work is actually done.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/longhorizon-harness/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/longhorizon-harness.md">Dossier ↗</a>
      <a href="https://github.com/AMAP-ML/LongHorizon-Harness">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://loopx-project.github.io/loopx/" rel="noopener noreferrer">LoopX</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/loopx/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The open, provider-neutral, stateful control plane for long-horizon agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/loopx/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/loopx.md">Dossier ↗</a>
      <a href="https://github.com/loopx-project/loopx">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://oh-my-codex.dev" rel="noopener noreferrer">oh-my-codex (OMX)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/oh-my-codex/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Start Codex stronger, then let OMX add better prompts, workflows, and runtime help when the work grows.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/oh-my-codex/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/oh-my-codex.md">Dossier ↗</a>
      <a href="https://github.com/Yeachan-Heo/oh-my-codex">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://oyafactory.com/" rel="noopener noreferrer">Oya Factory</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/oya-factory/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">It’s 2026. Still shipping with one agent?</p>
    <div class="service-card__actions">
      <a href="{{ '/services/oya-factory/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/oya-factory.md">Dossier ↗</a>
      <a href="https://github.com/oya-browser/keel">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://peerd.ai" rel="noopener noreferrer">peerd</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/peerd/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">peerd: the AI agent harness native to the browser</p>
    <div class="service-card__actions">
      <a href="{{ '/services/peerd/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/peerd.md">Dossier ↗</a>
      <a href="https://github.com/NotASithLord/peerd">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/pizza-bot-app/pizza-bot" rel="noopener noreferrer">Pizza Bot</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pizza-bot/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Pizza Bot is an inbox for long-running AI work.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pizza-bot/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/pizza-bot.md">Dossier ↗</a>
      <a href="https://github.com/pizza-bot-app/pizza-bot">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://qm.ycombinator.com" rel="noopener noreferrer">QM</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/qm/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A multiplayer agent harness for work. In Slack and on the web.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/qm/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/qm.md">Dossier ↗</a>
      <a href="https://github.com/yc-software/qm">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.reefinfra.ai" rel="noopener noreferrer">Reef</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/reef/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Infrastructure for continually self-improving agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/reef/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/reef.md">Dossier ↗</a>
      <a href="https://github.com/Human-Agent-Society/reef">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/ruvnet/ruflo" rel="noopener noreferrer">Ruflo</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/ruflo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">An agent meta-harness for Claude Code and Codex.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/ruflo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/ruflo.md">Dossier ↗</a>
      <a href="https://github.com/ruvnet/ruflo">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://sqwakie.si" rel="noopener noreferrer">Sqwakie</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sqwakie/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A walkie-talkie for your team&#39;s AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sqwakie/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/sqwakie.md">Dossier ↗</a>
      <a href="https://github.com/alexcarney460-hue/walkie">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/skillsynchq/txcript" rel="noopener noreferrer">txcript</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/txcript/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Continue your conversation in another coding agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/txcript/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/txcript.md">Dossier ↗</a>
      <a href="https://github.com/skillsynchq/txcript">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://yylo.dev" rel="noopener noreferrer">YYLO</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/yylo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run the work. Keep the memory.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/yylo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/yylo.md">Dossier ↗</a>
      <a href="https://github.com/yylo-dev/yylo">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Previous collection</small><strong>← Agent Runtime & Infrastructure</strong></a>
  <a href="{{ '/categories/memory-and-state/' | relative_url }}"><small>Next collection</small><strong>Memory & State →</strong></a>
</nav>
