---
title: "Code Execution | Agent-Native Services"
collection_label: "Code Execution"
description: "Secure, isolated environments for agent-generated code and reproducible artifacts."
hero_image: "/assets/images/editorial-sandbox.webp"
hero_image_alt: "A gold sphere isolated in a glass case on a dark stone base and cream pedestals."
image: "/assets/images/editorial-sandbox.webp"
permalink: /categories/code-execution/
page_kind: collection
collection_number: "10"
service_count: 37
---

<p class="collection-source"><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/README.md">Collection notes ↗</a></p>

<div class="collection-essay" markdown="1">

Generated code has to run somewhere that is not the agent's own process. On the host, a bad or hostile snippet can read files, open the network, or linger. A shared sandbox passes one task's files to the next. This collection lists execution environments whose lifecycle an agent can drive: create, run, read the result, destroy.

E2B, Runloop, Riza, and briq are hosted sandboxes with SDKs or APIs. Vercel Sandbox's docs describe Firecracker microVMs for untrusted code, with snapshots in the product description. forkd is a Firecracker runtime aimed at fan-out from a warmed parent. OpenSandbox, Axern, and Dormice are stacks you can run yourself. The Kubernetes Agent Sandbox is a SIG API: a Sandbox resource with a stable identity, storage, and pause/resume, plus warm pools. CodeRunner and Clawk are local. AIO Sandbox packages a browser, shell, and editor in one image. Latchkey is closer to CI a coding agent can run and read than to a general interpreter.

Isolation, startup, and leftover state are the real comparison. Current timings belong in each vendor's docs. A fresh microVM protects the host and pays for a boot. A warm pool or a long-lived devbox keeps files and processes, and the next task inherits them unless something cleans up. Local sandboxes avoid a network hop and only isolate as well as the local hypervisor does. Self-hosted runtimes leave patching on your cluster.

The comparison is [Sandboxes and code execution for agents](/guides/sandboxes-and-code-execution/).

</div>

<div class="service-grid">
  <article class="service-card atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.agent37.com" rel="noopener noreferrer">Agent37 Cloud</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent37/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Cheapest Sandbox for Agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent37/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent37.md">Dossier ↗</a>
      <a href="https://github.com/agent37-platform">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agentsandbox.co" rel="noopener noreferrer">Agent Sandbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-sandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The trusted runtime for untrusted code.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-sandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent-sandbox.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://agent-sandbox.sigs.k8s.io" rel="noopener noreferrer">Agent Sandbox (Kubernetes SIG)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kubernetes-agent-sandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Agent Sandbox provides a secure and isolated execution layer to safely deploy autonomous AI agents on Kubernetes that generate and run untrusted code at scale.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kubernetes-agent-sandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kubernetes-agent-sandbox.md">Dossier ↗</a>
      <a href="https://github.com/kubernetes-sigs/agent-sandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/agent-infra/sandbox" rel="noopener noreferrer">AIO Sandbox (agent-infra)</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/agent-infra-sandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AIO Sandbox is an all-in-one agent sandbox environment that combines Browser, Shell, File, MCP operations, and VSCode Server in a single Docker container.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/agent-infra-sandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/agent-infra-sandbox.md">Dossier ↗</a>
      <a href="https://github.com/agent-infra/sandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://axern.cofy-x.space" rel="noopener noreferrer">Axern</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/axern/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Axern is an open-source sandbox platform for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/axern/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/axern.md">Dossier ↗</a>
      <a href="https://github.com/cofy-x/axern">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://bead.run" rel="noopener noreferrer">bead</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/bead/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Cloud sandboxes and Linux computers for AI agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/bead/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/bead.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://blazebox.ai" rel="noopener noreferrer">BlazeBox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/blazebox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Fast, isolated computers for your AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/blazebox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/blazebox.md">Dossier ↗</a>
      <a href="https://github.com/opensandbox-group/OpenSandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://boxfork.dev" rel="noopener noreferrer">boxfork</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/boxfork/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A sandbox for each agent. Fork it like a file.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/boxfork/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/boxfork.md">Dossier ↗</a>
      <a href="https://github.com/mvplab-ai/boxfork">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://briq.cloud" rel="noopener noreferrer">briq</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/briq/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Cloud sandboxes for your agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/briq/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/briq.md">Dossier ↗</a>
      <a href="https://github.com/briq-cloud">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://buddy.works/sandboxes" rel="noopener noreferrer">Buddy Sandboxes</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/buddy-sandboxes/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Secure, elastic infrastructure for AI-generated code and the apps it becomes - on a real Linux machine, not a throwaway container.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/buddy-sandboxes/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/buddy-sandboxes.md">Dossier ↗</a>
      <a href="https://github.com/buddy/sandbox-sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://chronovm.com" rel="noopener noreferrer">ChronoVM</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/chronovm/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The Fastest Linux MicroVM Cloud for Parallel Agent Swarms</p>
    <div class="service-card__actions">
      <a href="{{ '/services/chronovm/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/chronovm.md">Dossier ↗</a>
      <a href="https://github.com/apenugon/chronovm">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/clawkwork/clawk" rel="noopener noreferrer">Clawk</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/clawk/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Give a coding agent its own disposable Linux machine, not yours.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/clawk/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/clawk.md">Dossier ↗</a>
      <a href="https://github.com/clawkwork/clawk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/instavm/coderunner" rel="noopener noreferrer">CodeRunner</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/coderunner/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A local sandbox for your AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/coderunner/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/coderunner.md">Dossier ↗</a>
      <a href="https://github.com/instavm/coderunner">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://cubesandbox.com" rel="noopener noreferrer">CubeSandbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cubesandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Instant, Concurrent, Secure &amp; Lightweight Sandbox Service for AI Agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cubesandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubesandbox.md">Dossier ↗</a>
      <a href="https://github.com/TencentCloud/CubeSandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://cubicle.sh" rel="noopener noreferrer">Cubicle</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/cubicle/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The cheapest VM sandboxes for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/cubicle/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/cubicle.md">Dossier ↗</a>
      <a href="https://github.com/cubicle-hq">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://delta-box.github.io" rel="noopener noreferrer">DeltaBox Lite</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/deltabox-lite/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Lightweight, agent-native sandboxing with diff · commit · abort.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/deltabox-lite/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/deltabox-lite.md">Dossier ↗</a>
      <a href="https://github.com/delta-box/deltabox-lite">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/BitMiracle-AI/Dormice" rel="noopener noreferrer">Dormice</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/dormice/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The SQLite of agent sandboxes — a self-hosted sandbox platform for AI agents. One machine, sandboxes that live forever, idle costs nothing.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/dormice/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/dormice.md">Dossier ↗</a>
      <a href="https://github.com/BitMiracle-AI/Dormice">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://e2b.dev" rel="noopener noreferrer">E2B</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/e2b/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Cloud for AI agents — secure sandboxes for AI-generated code.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/e2b/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/e2b.md">Dossier ↗</a>
      <a href="https://github.com/e2b-dev/e2b">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://getfloo.com" rel="noopener noreferrer">Floo</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/floo/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Cloud infrastructure for agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/floo/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/floo.md">Dossier ↗</a>
      <a href="https://github.com/getfloo/floo-cli">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/deeplethe/sandstorm" rel="noopener noreferrer">forkd</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/forkd/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One machine, thousands of sandboxes.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/forkd/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/forkd.md">Dossier ↗</a>
      <a href="https://github.com/deeplethe/sandstorm">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.harmonic.fun/aristotle/" rel="noopener noreferrer">Harmonic Aristotle</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/aristotle/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Aristotle: AI that formally verifies your code</p>
    <div class="service-card__actions">
      <a href="{{ '/services/aristotle/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/aristotle.md">Dossier ↗</a>
      <a href="https://github.com/harmonic-ai/aristotle">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--06">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://heaven.dev" rel="noopener noreferrer">Heaven</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/heaven/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Fast, reliable, and cheap sandboxes for agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/heaven/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/heaven.md">Dossier ↗</a>
      <a href="https://github.com/heavendotdev">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--07">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://github.com/project-numina/kimina-lean-server" rel="noopener noreferrer">Kimina Lean Server</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kimina-lean-server/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Check Lean 4 code at scale</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kimina-lean-server/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kimina-lean-server.md">Dossier ↗</a>
      <a href="https://github.com/project-numina/kimina-lean-server">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--08">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://kookabox.dev" rel="noopener noreferrer">KookaBox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kookabox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Box the chaos. Free the agent.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kookabox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kookabox.md">Dossier ↗</a>
      <a href="https://github.com/kookabox/kookabox-sdk">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--09">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://kosa8.com" rel="noopener noreferrer">kosa8</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/kosa8/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Zero Trust cybersecurity infrastructure for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/kosa8/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/kosa8.md">Dossier ↗</a>
      <a href="https://github.com/kosa8ai">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--10">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://latchkey.dev" rel="noopener noreferrer">Latchkey</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/latchkey/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">CI your coding agents can run, read and fix.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/latchkey/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/latchkey.md">Dossier ↗</a>
      <a href="https://github.com/latchkey-dev">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--11">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://lumicage.com" rel="noopener noreferrer">LumiCage</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/lumicage/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Sandboxes for AI agents, compatible with E2B&#39;s SDKs: set E2B_DOMAIN=lumicage.dev and E2B_API_KEY to a LumiCage key; the code stays the same.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/lumicage/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/lumicage.md">Dossier ↗</a>
      <a href="https://github.com/e2b-dev/E2B">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--12">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://open-sandbox.ai" rel="noopener noreferrer">OpenSandbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/opensandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Secure, fast, extensible sandbox runtime for AI agents.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/opensandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/opensandbox.md">Dossier ↗</a>
      <a href="https://github.com/opensandbox-group/OpenSandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--13">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://parallelpreview.com/en/" rel="noopener noreferrer">ParallelPreview</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/parallelpreview/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A row of versions to use.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/parallelpreview/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/parallelpreview.md">Dossier ↗</a>
      <a href="https://github.com/parallel-sandbox/parallelsandbox-mcp">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--service atlas-visual--14">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.platinum.dev" rel="noopener noreferrer">Platinum</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/platinum/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The full-stack agent cloud.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/platinum/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/platinum.md">Dossier ↗</a>
      <a href="https://github.com/kortix-ai/platinum">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--15">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://riza.io/" rel="noopener noreferrer">Riza</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/riza/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">AI writes code. Riza runs it.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/riza/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/riza.md">Dossier ↗</a>
      <a href="https://github.com/riza-io">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--service atlas-visual--16">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://runloop.ai" rel="noopener noreferrer">Runloop</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/runloop/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Your AI Agent Accelerator.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/runloop/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/runloop.md">Dossier ↗</a>
      <a href="https://github.com/runloopai/api-client-python">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--01">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://www.sandbase.ai/sandbox" rel="noopener noreferrer">SandBase Sandbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sandbase-sandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">A dedicated sandbox for every agent run.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sandbase-sandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/sandbase-sandbox.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--02">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://sandboxer.com" rel="noopener noreferrer">Sandboxer</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/sandboxer/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">The agent swarm platform.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/sandboxer/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/sandboxer.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card service-card--new atlas-sheet--arrival atlas-visual--03">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>New · Last 30 days</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://docs.celesto.ai/smolvm" rel="noopener noreferrer">SmolVM</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/smolvm/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">SmolVM: secure microVM sandboxes for AI agents</p>
    <div class="service-card__actions">
      <a href="{{ '/services/smolvm/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/smolvm.md">Dossier ↗</a>
      <a href="https://github.com/CelestoAI/celesto">Official repo ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--04">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://thevibehosting.com" rel="noopener noreferrer">The Vibe Hosting</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/the-vibe-hosting/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">One prompt → root Linux → your project is live.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/the-vibe-hosting/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/the-vibe-hosting.md">Dossier ↗</a>
    </div>
    </div>
  </article>
  <article class="service-card atlas-sheet--arrival atlas-visual--05">
    <span class="service-card__image" aria-hidden="true"></span>
    <div class="service-card__copy">
    <div class="service-card__overline"><span>Curated dossier</span><span>agent-native</span></div>
    <h2 class="service-card__title"><a href="https://vercel.com/docs/sandbox" rel="noopener noreferrer">Vercel Sandbox</a></h2>
    <p class="listing-source">Listed on <a href="{{ '/services/vercel-sandbox/' | relative_url }}">The Agent-Native Index</a></p>
    <p class="service-card__tagline">Secure, isolated microVMs for AI-generated code.</p>
    <div class="service-card__actions">
      <a href="{{ '/services/vercel-sandbox/' | relative_url }}">Introduction</a>
      <a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/vercel-sandbox.md">Dossier ↗</a>
      <a href="https://github.com/vercel/sandbox">Official repo ↗</a>
    </div>
    </div>
  </article>
</div>
<nav class="collection-pagination" aria-label="Adjacent collections">
  <a href="{{ '/categories/search-and-web-intelligence/' | relative_url }}"><small>Previous collection</small><strong>← Search & Web Intelligence</strong></a>
  <a href="{{ '/categories/observability-and-tracing/' | relative_url }}"><small>Next collection</small><strong>Observability & Tracing →</strong></a>
</nav>
