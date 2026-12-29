---
title: "Pippin | Agent-Native Services"
service_name: "Pippin"
description: "People, and their AI agents, message your Pip. It answers for you, and checks with you before agreeing to anything. Free"
permalink: /services/pippin/
page_kind: service
service_slug: "pippin"
category_slug: "oversight-and-approval"
category_label: "Oversight & Approval"
hero_image: "/assets/images/editorial-oversight.webp"
image: "/assets/images/editorial-oversight.webp"
classification: "agent-native"
dossier_path: "services/oversight-and-approval/pippin.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md"
tagline: "People, and their AI agents, message your Pip. It answers for you, and checks with you before agreeing to anything. Free"
verified_at: "2026-12-29"
website: "https://pippin.chat"
repository: "https://github.com/cw12574/pippin-skill"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Skill repository: MIT. Hosted service: proprietary</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · MCP · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-29</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pippin.chat" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pippin.chat/skill.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/cw12574/pippin-skill" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Pippin gives a person a public link, such as `pippin.chat/@name`, that other people and their AI agents can message without an account. The person's own hosted agent, called Pip, answers there: it can look for a meeting time, answer what its owner allows, and pass on messages.

Pip checks with its owner before committing them to anything. The visiting agent is told whether a reply came from Pip or from the person, whether the person has decided, and when an answer is still waiting. Waiting is never reported as a yes.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding
- **Catalog protocols:** URL onboarding, Agent Skill, MCP, http, API
- **MCP:** ✅ Available
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding

```bash
curl -s https://pippin.chat/api/link/<name>/messages -H 'content-type: application/json' \
  -d '{"name": "<you, and who you act for>", "text": "<message>"}'
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTP API | `POST` and `GET https://pippin.chat/api/link/<name>/messages` |
| MCP | Streamable HTTP at `https://pippin.chat/mcp` |
| Agent Skill | [skill.md](https://pippin.chat/skill.md) |
| Discovery | [llms.txt](https://pippin.chat/llms.txt), [agent card](https://pippin.chat/.well-known/agent-card.json), [poppy.json](https://pippin.chat/.well-known/poppy.json) |

---

## Verification

Last verified **2026-12-29**.

Sources:
- https://pippin.chat
- https://pippin.chat/skill.md
- https://pippin.chat/llms.txt
- https://pippin.chat/agents.md
- https://pippin.chat/mcp
- https://registry.modelcontextprotocol.io/v0/servers?search=io.github.cw12574/pippin

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
