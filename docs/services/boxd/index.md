---
title: "boxd | Agent-Native Services"
service_name: "boxd"
description: "Composable computers for Devs and Agents"
permalink: /services/boxd/
page_kind: service
service_slug: "boxd"
category_slug: "agent-runtime-and-infrastructure"
category_label: "Agent Runtime & Infrastructure"
hero_image: "/assets/images/editorial-runtime.webp"
image: "/assets/images/editorial-runtime.webp"
classification: "agent-native"
dossier_path: "services/agent-runtime-and-infrastructure/boxd.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/boxd.md"
tagline: "Composable computers for Devs and Agents"
verified_at: "2026-12-22"
website: "https://boxd.sh"
repository: "https://github.com/boxd-sh/sdk"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Runtime &amp; Infrastructure</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">SDKs MIT. Self-host installer Apache-2.0. The hosted service and the boxd binaries are closed source</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">URL onboarding · Agent Skill · GRPC · CLI · SDK · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-22</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://boxd.sh" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://docs.boxd.sh" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/boxd-sh/sdk" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/boxd.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

boxd gives each agent a Linux computer of its own. Every machine is a KVM microVM with its own kernel, network stack and disk, and the code inside has root on it ([sandbox docs](https://docs.boxd.sh/use-cases/sandboxes)). Machines are persistent. After 4 hours without network traffic (the default) a machine hibernates, and it wakes on the next request with its processes still running ([docs](https://docs.boxd.sh/guides/suspend-resume)), and a running one can be forked with its memory and disk ([docs](https://docs.boxd.sh/guides/fork)).

The [agents API](https://docs.boxd.sh/guides/agents) runs Claude Code, Codex or Antigravity as a session inside a machine. A program or another agent sends it messages, follows its events and collects the reply. The agent keeps working when the caller disconnects.

Two opt-in controls limit what an agent can reach or leak: an [egress allowlist](https://docs.boxd.sh/guides/egress-allowlist), which code inside the machine can't change, and [host-bound secrets](https://docs.boxd.sh/guides/env-secrets#host-bound-secrets), where the machine only holds a placeholder.

---

## Agent-facing interfaces

- **Interaction pattern:** URL Onboarding ⚠️ (partial).
- **Catalog protocols:** URL onboarding, Agent Skill, GRPC, CLI, SDK, http, API
- **MCP:** ⚠️ Not yet published for machines
- **Agent Skill:** ✅ Available
- **Onboarding type:** `url`

## How agents onboard

**Interaction pattern:** URL Onboarding ⚠️ (partial).

```
Read https://boxd.sh/llms.txt and follow the instructions.
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-runtime-and-infrastructure/boxd.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `boxd`, with `--json` output ([reference](https://docs.boxd.sh/cli/commands)) |
| Python SDK | `pip install boxd` ([reference](https://docs.boxd.sh/reference/python-sdk)) |
| TypeScript SDK | `npm install @boxd-sh/sdk` ([reference](https://docs.boxd.sh/reference/typescript-sdk)) |
| gRPC API | For other languages ([reference](https://docs.boxd.sh/reference/grpc-api)) |
| SSH and HTTPS | Each machine has its own address |
| Agent instructions | https://boxd.sh/llms.txt and https://docs.boxd.sh/llms.txt |

---

## Verification

Last verified **2026-12-22**.

Sources:
- https://boxd.sh
- https://boxd.sh/llms.txt
- https://docs.boxd.sh/guides/agents
- https://docs.boxd.sh/use-cases/sandboxes
- https://docs.boxd.sh/guides/egress
- https://github.com/boxd-sh/sdk

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-runtime-and-infrastructure/' | relative_url }}"><small>Collection</small><strong>← Agent Runtime &amp; Infrastructure</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
