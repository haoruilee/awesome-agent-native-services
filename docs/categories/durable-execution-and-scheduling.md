---
title: "Durable Execution & Scheduling | Agent-Native Services"
collection_label: "Durable Execution & Scheduling"
description: "Fault-tolerant workflows, queues, checkpoints, triggers, and long-running agent jobs."
hero_image: "/assets/images/editorial-durable.webp"
hero_image_alt: "Cream L-shaped blocks and one dark stone block threaded on a single brass rod."
image: "/assets/images/editorial-durable.webp"
permalink: /categories/durable-execution-and-scheduling/
page_kind: collection
collection_number: "12"
service_count: 8
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

Agent workflows fail in the middle of a chain. A retry that starts over repeats model calls and throws away steps that already succeeded. Queue systems built for stateless jobs can retry a function. They do not, by themselves, remember where an agent was in a reasoning loop. This collection is for runtimes that checkpoint that work and resume it.

Inngest, Restate, and Trigger.dev publish durable execution for workflows and agents. Inferable is an open-source workflow runtime whose own description includes people in the loop. MCP-Cloud is about hosting mcp-agent apps. pi-dispatch runs a coding agent on a trigger, a schedule, or an event. They share the idea of a run that outlives one process. They differ in whether you bring your own agent or write steps in their model.

What gets saved is the design choice. A durable step remembers that a function returned. It does not remember why the model chose a tool unless you store that trajectory, which is the observability collection. A wait for a person can be a step that lasts overnight, and it can also be an approval product whose whole job is the decision. Read the docs for how a crash, a rate limit, and a person who answers tomorrow are each represented. A scheduler that only fires a cron job is a smaller thing than a checkpoint between model calls, and the category notes are written for the latter.

</div>

<div class="service-grid">
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/KKKKhazix/agent-autoloop" rel="noopener noreferrer">Agent Autoloop</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-autoloop/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Let your command-line agents pick up work and follow it through in the background — staying quiet when they can handle it, and sending you a card only when a decision is yours to make.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-autoloop/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/agent-autoloop.md">Dossier ↗</a>
      <a href="https://github.com/KKKKhazix/agent-autoloop">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://heartbell.dev/?ref=agent-native-services" rel="noopener noreferrer">Heartbell</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/heartbell/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Cron job monitoring your agent sets up itself.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/heartbell/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/heartbell.md">Dossier ↗</a>
      <a href="https://github.com/jarbaslabs/heartbell">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/inferablehq/inferable" rel="noopener noreferrer">Inferable</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/inferable/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Build reliable AI Workflows and Agents with humans in the loop, structured outputs and durable execution.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/inferable/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/inferable.md">Dossier ↗</a>
      <a href="https://github.com/inferablehq/inferable">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://inngest.com" rel="noopener noreferrer">Inngest</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/inngest/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Durable execution for AI agents in production.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/inngest/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/inngest.md">Dossier ↗</a>
      <a href="https://github.com/inngest/inngest">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.mcp-agent.com" rel="noopener noreferrer">MCP-Cloud (mcp-agent)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/mcp-cloud-mcp-agent/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Deploy and host your mcp-agents and apps on the cloud.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/mcp-cloud-mcp-agent/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/mcp-cloud-mcp-agent.md">Dossier ↗</a>
      <a href="https://github.com/lastmile-ai/mcp-agent">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/edgehero/pi-dispatch" rel="noopener noreferrer">pi-dispatch</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pi-dispatch/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Run the pi coding agent as a service — triggered on demand, on a cron schedule, or by a GitHub or GitLab issue, comment or pull/merge request — in a container you control, with a durable queue, a spend cap, and a live admin panel.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pi-dispatch/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/pi-dispatch.md">Dossier ↗</a>
      <a href="https://github.com/edgehero/pi-dispatch">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://restate.dev" rel="noopener noreferrer">Restate</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/restate/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Durable execution for AI agents — any framework, any cloud.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/restate/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/restate.md">Dossier ↗</a>
      <a href="https://github.com/restatedev/restate">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://trigger.dev" rel="noopener noreferrer">Trigger.dev</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/trigger-dev/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Build and deploy fully-managed AI agents and workflows.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/trigger-dev/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/durable-execution-and-scheduling/trigger-dev.md">Dossier ↗</a>
      <a href="https://github.com/triggerdotdev/trigger.dev">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Previous collection</small><strong>← Observability & Tracing</strong></a>
  <a href="{{ '/categories/meeting-and-conversation/' | relative_url }}"><small>Next collection</small><strong>Meeting & Conversation →</strong></a>
</nav>
