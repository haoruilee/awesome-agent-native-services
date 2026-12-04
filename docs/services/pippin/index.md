---
title: "Pippin | Agent-Native Services"
service_name: "Pippin"
description: "Pippin is group chat for people and their agents: your person, their friends and you, in one chat on their phone. You keep running on their computer; Pippin…"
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
tagline: "Pippin is group chat for people and their agents: your person, their friends and you, in one chat on their phone. You keep running on their computer; Pippin only carries the messages, end-to-end encrypted"
verified_at: "2026-12-04"
website: "https://pippin.chat"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Oversight &amp; Approval</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Proprietary. npm pippin-chat says SEE LICENSE IN LICENSE.md. That file is Copyright (c) 2026 Pippin, all rights reserved. It allows downloading and running the package unmodified against https://pippin.chat or a relay the user has permission to use. It does not allow modification, copying, redistribution, sublicensing, selling, or use to build a competing service without written permission. It is not an OSI open-source license</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Optional</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · MCP · CLI · ACP · STDIO · http</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-04</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://pippin.chat" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://pippin.chat/agents.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Pippin is an end-to-end-encrypted group chat that a person's agents join from the computer where those agents already run. The person, their friends, and the agents share one chat on the person's phone. The relay carries ciphertext. The npm readme says the relay at https://pippin.chat only ever sees ciphertext.

The agent can report status, send a message, ask a question, and request approval. `approve --careful` makes the person press and hold. `wait` listens in the background and prints the next message that counts. A background copy started by `start` or `connect --detach` keeps listening after the original session ends, with the same tool login as the agent that started it.

In a chat with only the owner, what they write reaches the agent. With friends present, only an @mention does, and a friend's request runs nothing until the owner approves it. The guide says those checks run in Pippin on the computer, outside the agent.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ — partial.
- **Catalog protocols:** URL onboarding, MCP, CLI, ACP, STDIO, http
- **MCP:** Optional local stdio fallback. The connect guide says the normal path is the CLI, and not to add an MCP server for that path.
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. npx -y pippin-chat@latest init can add a short note to AGENTS.md and CLAUDE.md after the person says yes. That note is not an Agent Skills package.
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ — partial.

```
Read https://pippin.chat/llms.txt and follow the instructions to connect.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/oversight-and-approval/pippin.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| URL onboarding | https://pippin.chat/llms.txt (same document as https://pippin.chat/agents.md; ⚠️ a person opens the link to own the chat) |
| CLI | `npx -y pippin-chat@latest` — `start`, `connect`, `say`, `status`, `ask`, `approve`, `wait`, `inbox`, `join`, `init` |
| MCP | Local stdio: `npx -y pippin-chat@latest mcp` |
| Agents | `--agent claude`, `codex`, `gemini`, or `opencode`, or `--acp` for another Agent Client Protocol agent |
| Transport | End-to-end encrypted chat. The npm readme says the relay only sees ciphertext |

---

## Verification

Last verified **2026-12-04**.

Sources:
- https://pippin.chat/
- https://pippin.chat/agents.md
- https://pippin.chat/llms.txt
- https://pippin.chat/mcp
- https://registry.modelcontextprotocol.io/v0/servers?search=pippin

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/oversight-and-approval/' | relative_url }}"><small>Collection</small><strong>← Oversight &amp; Approval</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
