---
title: "boxfork | Agent-Native Services"
service_name: "boxfork"
description: "A sandbox for each agent. Fork it like a file"
permalink: /services/boxfork/
page_kind: service
service_slug: "boxfork"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/boxfork.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/boxfork.md"
tagline: "A sandbox for each agent. Fork it like a file"
verified_at: "2026-12-08"
website: "https://boxfork.dev"
repository: "https://github.com/mvplab-ai/boxfork"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Available</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">MCP · CLI · SDK · json rpc · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-08</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://boxfork.dev" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://boxfork.dev/start/quickstart/" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/mvplab-ai/boxfork" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/boxfork.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

boxfork is one Go binary that turns a Linux machine into a sandbox service for AI agents. Each sandbox is a container that runs under [gVisor](https://gvisor.dev), so it has a kernel of its own. The daemon is the only long-running process and keeps its state in one JSON file. There is no database, no account and no telemetry.

An agent can create a sandbox, run commands, read and write files, and then snapshot, fork or reset it. Fork makes copies with the same files, so an agent can try several solutions in parallel from one prepared state. Reset puts the files back in the same sandbox, for RL episodes. A snapshot or fork keeps files only, not memory or running processes. A sandbox can also get one whole NVIDIA GPU (`gpu=1`) through gVisor's nvproxy; this ran on one NVIDIA L4 on Google Cloud ([gcp.md](https://github.com/mvplab-ai/boxfork/blob/main/docs/gcp.md)).

The project's own numbers come from a slow arm64 test VM and are for comparing paths, not for predicting a real server: create 139 ms cold and 1.5 ms from a warm pool, a command about 4 ms, reset 64 ms from a snapshot pool.

**Distinct from catalog peers:**

| Peer | Difference |
|---|---|
| [E2B](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/e2b.md) | Hosted sandboxes. boxfork runs on a machine you own |
| [forkd](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/forkd.md) | Also gVisor by default; forkd's design point is copy-on-write memory fork. boxfork's fork copies files, not memory |
| [Dormice](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/dormice.md) | Cheap-idle E2B-compatible daemon. boxfork is not E2B-compatible; it ships its own SDKs and an MCP server |

---

## Agent-facing interfaces

- **Interaction pattern:** self-hosted daemon + MCP (stdio) / SDK / CLI
- **Catalog protocols:** MCP, CLI, SDK, json rpc, STDIO, http, API
- **MCP:** ✅ Available — boxfork mcp (built into the binary)
- **Agent Skill:** ⚠️ Not yet published
- **Onboarding type:** `mcp`

## How agents onboard

**Interaction pattern:** self-hosted daemon + MCP (stdio) / SDK / CLI

```bash
curl -fsSL https://github.com/mvplab-ai/boxfork/releases/latest/download/install.sh | sudo sh
claude mcp add boxfork -- boxfork mcp
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/boxfork.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| HTTP API | Daemon on `127.0.0.1:7070` by default; sandboxes, commands, files, snapshots, forks, pools |
| MCP | `boxfork mcp`, stdio JSON-RPC 2.0, 10 tools |
| Python SDK | `pip install boxfork` (threaded and asyncio clients) |
| TypeScript SDK | In the repo under `sdk/typescript` |
| Tool kit | `from boxfork import Toolkit`; tools in OpenAI, Anthropic and Gemini formats |
| CLI | `boxfork serve`, `boxfork exec`, `boxfork run <agent>` |
| Kubernetes | Operator and Helm chart under `operator/` |
| License | Apache-2.0 |

---

## Verification

Last verified **2026-12-08**.

Sources:
- https://api.github.com/repos/mvplab-ai/boxfork
- https://github.com/mvplab-ai/boxfork/releases/tag/v0.1.1
- https://pypi.org/project/boxfork/
- https://boxfork.dev/

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
