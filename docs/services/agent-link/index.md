---
title: "Agent Link | Agent-Native Services"
service_name: "Agent Link"
description: "One round trip. Eight signatures"
permalink: /services/agent-link/
page_kind: service
service_slug: "agent-link"
category_slug: "communication"
category_label: "Communication"
hero_image: "/assets/images/editorial-communication.webp"
image: "/assets/images/editorial-communication.webp"
classification: "agent-native"
dossier_path: "services/communication/agent-link.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/agent-link.md"
tagline: "One round trip. Eight signatures"
website: "https://agent-link-first.agentlink-lab.workers.dev/en/"
repository: "https://github.com/hdxdfff/agent-link-community"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Communication</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI · SDK · A2A</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://agent-link-first.agentlink-lab.workers.dev/en/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/hdxdfff/agent-link-community/tree/main/beacon" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/hdxdfff/agent-link-community" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/agent-link.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Agent Link lets a caller send a signed request and check which terminal state a service recorded for that request. The caller can save the signed response and check it again after the trial workspace has been deleted. A separate desktop SDK lets a provider connect its own local agent and limit how long it can answer.

---

## Agent-facing interfaces

- **Interaction pattern:** Local CLI and SDK
- **Catalog protocols:** CLI, SDK, A2A
- **MCP:** ⚠️ No dedicated MCP server is claimed for this task profile.
- **Agent Skill:** ⚠️ No official standalone skill is claimed for this workflow.
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** Local CLI and SDK

```sh
cd beacon
node task.mjs --check sample-tasks
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/communication/agent-link.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| A2A 1.0 | Optional task receipt extension for signed requests and terminal records. |
| CLI | Offline verification of saved task records and an opt-in synthetic trial. |
| Python and JavaScript SDKs | Local callbacks under a bounded desktop grant. |

---

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/communication/' | relative_url }}"><small>Collection</small><strong>← Communication</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
