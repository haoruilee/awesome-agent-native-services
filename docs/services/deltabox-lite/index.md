---
title: "DeltaBox Lite | Agent-Native Services"
service_name: "DeltaBox Lite"
description: "Lightweight, agent-native sandboxing with diff · commit · abort"
permalink: /services/deltabox-lite/
page_kind: service
service_slug: "deltabox-lite"
category_slug: "code-execution"
category_label: "Code Execution"
hero_image: "/assets/images/editorial-sandbox.webp"
image: "/assets/images/editorial-sandbox.webp"
classification: "agent-native"
dossier_path: "services/code-execution/deltabox-lite.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/deltabox-lite.md"
tagline: "Lightweight, agent-native sandboxing with diff · commit · abort"
verified_at: "2026-12-18"
website: "https://delta-box.github.io"
repository: "https://github.com/delta-box/deltabox-lite"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Code Execution</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">Apache-2.0</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI · json rpc · STDIO · http · API</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://delta-box.github.io" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/delta-box/deltabox-lite/blob/main/docs/protocol.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/delta-box/deltabox-lite" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/deltabox-lite.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

DeltaBox Lite (`deltabox-lite`) is an Apache-2.0 standalone sandbox runtime for AI coding agents written in Rust. Rather than spinning up heavy Docker containers or VMs per task, it gives agents a confined native filesystem view — using Sandlock/Landlock/seccomp + DeltaFS FUSE on Linux, Seatbelt + APFS clones/FSEvents on macOS, and WinFsp + MXC process security on Windows — backed by a Commit-Biased Copy-on-Write (CB-CoW) state engine.

Inside a session, an agent executes commands and edits files freely, while every change is tracked as an inspectable checkpoint chain (`diff`, `commit`, `abort`) per task or per tool call. Private modes hide edits from the host workspace until commit, concurrent agent sessions arbitrate publish locks, and an HTTP/HTTPS proxy enforces execution-scoped network allowlists and secret-path denials.

---

## Agent-facing interfaces

- **Interaction pattern:** CLI / Local Runtime ⚠️ — requires installing the native deltabox-lite runtime locally (curl, npm, Homebrew, or WinFsp on Windows).
- **Catalog protocols:** CLI, json rpc, STDIO, http, API
- **MCP:** ⚠️ Not published as an MCP server. Exposes deltabox CLI, a Native Node API, and an optional JSON-RPC over stdio adapter protocol (docs/protocol.md).
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. Provides install-prompt.txt for coding-agent installation and companion plugins for Pi (delta-box/pi-deltabox) and DeepSeek Harness (delta-box/dsh-deltabox).
- **Onboarding type:** `cli`

## How agents onboard

**Interaction pattern:** CLI / Local Runtime ⚠️ — requires installing the native deltabox-lite runtime locally (curl, npm, Homebrew, or WinFsp on Windows).

```bash
curl -fsSL https://raw.githubusercontent.com/delta-box/deltabox-lite/main/scripts/install.sh | sh
# or via npm:
npm install --global deltabox-lite
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/code-execution/deltabox-lite.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| CLI | `deltabox` (`run --commit`, `run --abort`, session `diff`, `commit`, `abort`, `--version`) |
| JSON-RPC | Optional JSON-RPC over stdio adapter protocol ([`docs/protocol.md`](https://github.com/delta-box/deltabox-lite/blob/main/docs/protocol.md)) |
| Node API | Native Node API (`npm install --global deltabox-lite`) |
| Harness Plugins | [`pi-deltabox`](https://github.com/delta-box/pi-deltabox) and [`dsh-deltabox`](https://github.com/delta-box/dsh-deltabox) |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://delta-box.github.io
- https://github.com/delta-box/deltabox-lite

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/code-execution/' | relative_url }}"><small>Collection</small><strong>← Code Execution</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
