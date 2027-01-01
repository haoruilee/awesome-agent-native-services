---
title: "Oversight & Approval | Agent-Native Services"
collection_label: "Oversight & Approval"
description: "Approval, policy, escalation, and review boundaries for consequential agent actions."
hero_image: "/assets/images/editorial-oversight.webp"
hero_image_alt: "A black arched doorway in a plaster wall barred by a horizontal brass rod beside a burgundy column."
image: "/assets/images/editorial-oversight.webp"
permalink: /categories/oversight-and-approval/
page_kind: collection
collection_number: "04"
service_count: 13
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

Most of this catalog is about letting an agent finish a loop. This collection is about the step where the loop should stop. Sending mail, paying, deleting, or deploying can be the point of the agent, and it can also be the action a person still has to authorize. An approval product is the primitive that makes that pause part of the run, instead of an informal message someone might see.

HumanLayer, withHuman, and Preloop are positioned as approval layers. Sallyport is about letting an agent reach production systems while the keys stay elsewhere. Cordum describes itself as an open control plane. Tracekit is aimed at evidence for each action. Sondera Coding Agent Hooks is a reference monitor for coding agents. They do not block in the same place. Some inject an approve, deny, or edit back into the agent's context. Some wrap the tool. Some record the decision so a later review can see who allowed it.

A gate that lives only in the prompt can be argued past. A gate on the tool or the credential can refuse the call even when the model insists. A log written after the fact is evidence, which is the job of the observability collection, not a prevention. The category notes look for autonomous operation except at named decision points, a route to a person, and a way to put that person's answer back into the run. A status line that shows context pressure is an operator surface, listed under harnesses, and it is not this gate.

How the index draws that line is in [What makes a service agent-native](/guides/what-makes-a-service-agent-native/).

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/cordum-io/cordum" rel="noopener noreferrer">Cordum</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cordum/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The open agent control plane.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cordum/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/cordum.md">Dossier ↗</a>
      <a href="https://github.com/cordum-io/cordum">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://humanlayer.dev" rel="noopener noreferrer">HumanLayer</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/humanlayer/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Human in the Loop for AI Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/humanlayer/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/humanlayer.md">Dossier ↗</a>
      <a href="https://github.com/humanlayer/humanlayer">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://oversia.ai" rel="noopener noreferrer">Oversia</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/oversia/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your AI can spend and sign for you. Oversia makes it ask you first.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/oversia/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/oversia.md">Dossier ↗</a>
      <a href="https://github.com/sentinel-governance/oversia-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://pilotapp.dev" rel="noopener noreferrer">Pilot</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pilot/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">When your agent gets stuck, a person steps in</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pilot/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pilot.md">Dossier ↗</a>
      <a href="https://github.com/rozetyp/pilot">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://pippin.chat" rel="noopener noreferrer">Pippin</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pippin/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">People, and their AI agents, message your Pip. It answers for you, and checks with you before agreeing to anything. Free.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pippin/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md">Dossier ↗</a>
      <a href="https://github.com/cw12574/pippin-skill">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://postroute.app" rel="noopener noreferrer">PostRoute</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/postroute/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Publish from your AI agent. You decide what goes live.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/postroute/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/postroute.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://preloop.ai" rel="noopener noreferrer">Preloop</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/preloop/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Open Source Control Plane for AI Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/preloop/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/preloop.md">Dossier ↗</a>
      <a href="https://github.com/preloop/preloop">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://pushary.com" rel="noopener noreferrer">Pushary</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/pushary/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your agent froze, waiting for your yes.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/pushary/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pushary.md">Dossier ↗</a>
      <a href="https://github.com/Pushary">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://sallyport.dev" rel="noopener noreferrer">Sallyport</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sallyport/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Let your agent touch prod. Keep the keys.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sallyport/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/sallyport.md">Dossier ↗</a>
      <a href="https://github.com/OlegSotnikov/sallyport">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/sondera-ai/sondera-coding-agent-hooks" rel="noopener noreferrer">Sondera Coding Agent Hooks</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sondera-coding-agent-hooks/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A reference monitor for AI coding agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sondera-coding-agent-hooks/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/sondera-coding-agent-hooks.md">Dossier ↗</a>
      <a href="https://github.com/sondera-ai/sondera-coding-agent-hooks">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://tracekit.tech" rel="noopener noreferrer">Tracekit</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/tracekit/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Let your agents act. Prove every action.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/tracekit/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/tracekit.md">Dossier ↗</a>
      <a href="https://github.com/Cygnux-Labs/Tracekit">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://voicehook.ai/en?utm_source=agent-native&amp;utm_campaign=d72-agent-native" rel="noopener noreferrer">voicehook</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/voicehook/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One board for all your coding agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/voicehook/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/voicehook.md">Dossier ↗</a>
      <a href="https://github.com/voicehook-ai/voicehook-agent">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://withhuman.ai" rel="noopener noreferrer">withHuman</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/withhuman/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The approval layer for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/withhuman/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/withhuman.md">Dossier ↗</a>
      <a href="https://github.com/withHumanAI/withHuman">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/tool-access-and-integration/' | relative_url }}"><small>Previous collection</small><strong>← Tool Access & Integration</strong></a>
  <a href="{{ '/categories/commerce-and-payments/' | relative_url }}"><small>Next collection</small><strong>Commerce & Payments →</strong></a>
</nav>
