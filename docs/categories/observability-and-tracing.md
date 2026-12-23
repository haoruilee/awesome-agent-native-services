---
title: "Observability & Tracing | Agent-Native Services"
collection_label: "Observability & Tracing"
description: "Trajectories, costs, evidence, attribution, evaluation, and forensic replay for agent runs."
hero_image: "/assets/images/editorial-observability.webp"
hero_image_alt: "A cream stone block cut open to dark geological layers with a thin gold vein."
image: "/assets/images/editorial-observability.webp"
permalink: /categories/observability-and-tracing/
page_kind: collection
collection_number: "11"
service_count: 18
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

A traditional trace answers whether a request was slow. An agent run is a chain of model calls, tool calls, and retrieved text, and the useful question is which of those sent the next step wrong. CPU charts do not show that. This collection is for trajectory traces, evaluation, and replay aimed at the chain.

Langfuse, Laminar, OpenLIT, AgentOps, Braintrust, Galileo, and LangWatch mix tracing and evaluation, some as open-source collectors and some as hosted products. The dossiers are the place to see which is which. AgentSight is described as system-level observability. agent-inspect and Agent Trace are smaller, closer to the code that emitted the run. OrcaReplay is about replaying a failure later. AgentEvals is framed as scoring agents before they are in production. numbat is endpoint visibility into agent activity, with optional blocking described in its own docs. Overlap is normal. The report is not.

A useful record names the tool, the context that was inserted, and the output that followed. An evaluation set tells you whether a change helped, and only if you trust the cases. Replay lets someone walk a bad night again. None of those stop a tool call that should not have happened. That is an oversight gate, or a policy on a gateway. Read the product docs for what is stored, and for how long, before sending production prompts to a third party.

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://aevals.ai" rel="noopener noreferrer">AgentEvals</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentevals/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Ship Agents Reliably — Benchmark your agents before they hit production. AgentEvals scores performance and inference quality from OpenTelemetry traces — no re-runs, no guesswork.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentevals/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agentevals.md">Dossier ↗</a>
      <a href="https://github.com/agentevals-dev/agentevals">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/rajudandigam/agent-inspect" rel="noopener noreferrer">agent-inspect</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-inspect/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Local execution trees for TypeScript AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-inspect/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agent-inspect.md">Dossier ↗</a>
      <a href="https://github.com/rajudandigam/agent-inspect">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.agentops.ai" rel="noopener noreferrer">AgentOps</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentops/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AgentOps is the developer favorite platform for testing, debugging, and deploying AI agents and LLM apps.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentops/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agentops.md">Dossier ↗</a>
      <a href="https://github.com/AgentOps-AI/agentops">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://eunomia.dev/agentsight/" rel="noopener noreferrer">AgentSight</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agentsight/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">lightweight system-level observability for AI Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agentsight/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agentsight.md">Dossier ↗</a>
      <a href="https://github.com/eunomia-bpf/agentsight">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/Siddhant-K-code/agent-trace" rel="noopener noreferrer">Agent Trace</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-trace/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Observability for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-trace/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agent-trace.md">Dossier ↗</a>
      <a href="https://github.com/Siddhant-K-code/agent-trace">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agnost.ai" rel="noopener noreferrer">Agnost AI</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agnost-ai/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Self-Maintaining Evals Platform.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agnost-ai/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/agnost-ai.md">Dossier ↗</a>
      <a href="https://github.com/AgnostAI">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.braintrust.dev" rel="noopener noreferrer">Braintrust</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/braintrust/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Ship quality AI at scale&quot; — AI observability and evaluation.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/braintrust/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/braintrust.md">Dossier ↗</a>
      <a href="https://github.com/braintrustdata/autoevals">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://frijolito.app/llms.txt" rel="noopener noreferrer">Frijolito Notary</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/frijolito-notary/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/frijolito-notary/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/frijolito-notary.md">Dossier ↗</a>
      <a href="https://github.com/slyaidevelop/frijolito-plugins">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://galileo.ai" rel="noopener noreferrer">Galileo</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/galileo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Galileo is the AI observability and eval engineering platform where offline evals become production guardrails.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/galileo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/galileo.md">Dossier ↗</a>
      <a href="https://github.com/rungalileo">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.zenml.io/product/kitaru" rel="noopener noreferrer">Kitaru</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kitaru/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Insights from your agent&#39;s traces.&quot; — zenml-io/kitaru README</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kitaru/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/kitaru.md">Dossier ↗</a>
      <a href="https://github.com/zenml-io/kitaru">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://laminar.sh" rel="noopener noreferrer">Laminar</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/laminar/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source observability platform for long-running agents. Trace in one line, debug from any step, detect patterns at scale.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/laminar/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/laminar.md">Dossier ↗</a>
      <a href="https://github.com/lmnr-ai/lmnr">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://langfuse.com" rel="noopener noreferrer">Langfuse</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/langfuse/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source LLM observability, tracing, and evaluation for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/langfuse/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/langfuse.md">Dossier ↗</a>
      <a href="https://github.com/langfuse/langfuse">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://langwatch.ai" rel="noopener noreferrer">LangWatch</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/langwatch/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Open-source LLM Ops platform for tracing, evals, and guardrails.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/langwatch/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/langwatch.md">Dossier ↗</a>
      <a href="https://github.com/langwatch/langwatch">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/perplexityai/numbat" rel="noopener noreferrer">numbat</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/numbat/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Endpoint visibility into AI agent activity, with local detection, optional pre-action blocking, and forensic reconstruction.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/numbat/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/numbat.md">Dossier ↗</a>
      <a href="https://github.com/perplexityai/numbat">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://openlit.io" rel="noopener noreferrer">OpenLIT</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/openlit/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">OpenTelemetry-native observability for LLMs and AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/openlit/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/openlit.md">Dossier ↗</a>
      <a href="https://github.com/openlit/openlit">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/Continuum-AI-Corp/OrcaReplay" rel="noopener noreferrer">OrcaReplay</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/orcareplay/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your agent broke something at 2am. Replay it at 9am — exactly, offline, as many times as you like.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/orcareplay/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/orcareplay.md">Dossier ↗</a>
      <a href="https://github.com/Continuum-AI-Corp/OrcaReplay">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://misterio070.github.io/scanpay-landing/" rel="noopener noreferrer">ScanPay</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/scanpay/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Check the code before you run it.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/scanpay/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/scanpay.md">Dossier ↗</a>
      <a href="https://github.com/Misterio070/scanpay">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://traceroot.ai" rel="noopener noreferrer">traceroot</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/traceroot/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">the open-source platform that continuously improves your ai agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/traceroot/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/observability-and-tracing/traceroot.md">Dossier ↗</a>
      <a href="https://github.com/traceroot-ai/traceroot">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Previous collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/categories/durable-execution-and-scheduling/' | relative_url }}"><small>Next collection</small><strong>Durable Execution & Scheduling →</strong></a>
</nav>
