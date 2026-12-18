---
title: "Coucou | Agent-Native Services"
service_name: "Coucou"
description: "A tiny friend that lives in your Mac's notch — or at the top of your screen on Windows and Linux — and keeps an eye on your AI coding agent sessions. And…"
permalink: /services/coucou/
page_kind: service
service_slug: "coucou"
category_slug: "agent-harnesses-and-control-planes"
category_label: "Agent Harnesses & Operator Surfaces"
hero_image: "/assets/images/editorial-harness.webp"
image: "/assets/images/editorial-harness.webp"
classification: "agent-native"
dossier_path: "services/agent-harnesses-and-control-planes/coucou.md"
dossier_url: "https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/coucou.md"
tagline: "A tiny friend that lives in your Mac's notch — or at the top of your screen on Windows and Linux — and keeps an eye on your AI coding agent sessions. And now on your phone too: iPhone and Android"
verified_at: "2026-12-18"
website: "https://louis-cfm.github.io/coucou/"
repository: "https://github.com/Louis-CFM/coucou"
---

<ul class="service-page__chips">
<li><span class="service-page__chip-label">Collection</span><span class="service-page__chip-value">Agent Harnesses &amp; Operator Surfaces</span></li>
<li><span class="service-page__chip-label">Classification</span><span class="service-page__chip-value">agent-native</span></li>
<li><span class="service-page__chip-label">License</span><span class="service-page__chip-value">MIT (code; Coucou name, Mochi character, and sounds remain © Louis Raillé)</span></li>
<li><span class="service-page__chip-label">MCP</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Agent Skill</span><span class="service-page__chip-value">Unavailable</span></li>
<li><span class="service-page__chip-label">Interfaces</span><span class="service-page__chip-value">CLI</span></li>
<li><span class="service-page__chip-label">Verified</span><span class="service-page__chip-value">2026-12-18</span></li>
</ul>

<ul class="service-page__links">
<li><a href="https://louis-cfm.github.io/coucou/" rel="noopener noreferrer">Website ↗</a></li>
<li><a href="https://github.com/Louis-CFM/coucou/blob/main/docs/AGENTS.md" rel="noopener noreferrer">Docs ↗</a></li>
<li><a href="https://github.com/Louis-CFM/coucou" rel="noopener noreferrer">Official repo ↗</a></li>
<li><a href="https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/coucou.md" rel="noopener noreferrer">Full dossier on GitHub ↗</a></li>
</ul>

## What it does

Coucou is an open-source (MIT code) desktop and mobile operator companion built around the Mac notch (or top screen pill on Windows/Linux) and iPhone/Android Lock Screen / Dynamic Island. It watches live coding-agent sessions across Claude Code, Cursor, Codex, Gemini CLI, Antigravity, Copilot CLI, Muse Code, OpenCode, Amp, Hermes, and Claude Desktop, showing step-by-step file reads, edits (`+N -M` diffs), and session status per agent pill.

For Claude Code and Codex, Coucou surfaces interactive permission requests (`Allow / Deny / Always`) and `AskUserQuestion` prompts directly in the notch or on the phone, tracks 5-hour and weekly Claude/Codex plan usage limits, indexes Claude sessions locally (`coucou-brain`), and runs scheduled or repo-triggered "Mochi" sub-tasks locally or on Coucou Cloud ($9/month using the operator's own Anthropic key) that stage draft PRs or reviews for human confirmation. Alongside agent operations, the Mac app also bundles local Parakeet voice dictation, a call notetaker, and a read-only crypto portfolio pill.

---

## Agent-facing interfaces

- **Interaction pattern:** Hook / Socket Operator Surface ⚠️ — human-facing desktop and mobile companion requiring local app installation and agent hook configuration (optional Coucou Cloud for remote background Mochis is $9/month on your own Anthropic key).
- **Catalog protocols:** CLI
- **MCP:** ⚠️ No MCP server. Coucou connects to coding agents through native hook relays and newline-delimited JSON over a local Unix domain socket (nb.sock / coucou.sock, forwardable over SSH via COUCOU_SOCKET) or Windows named pipe (\\.\pipe\coucou-<user-SID>).
- **Agent Skill:** ⚠️ Not yet published as an npx skills add package. Third-party hook integration is documented in docs/AGENTS.md, and macOS session indexing uses npm install -g coucou-brain.
- **Onboarding type:** `other`

## How agents onboard

**Interaction pattern:** Hook / Socket Operator Surface ⚠️ — human-facing desktop and mobile companion requiring local app installation and agent hook configuration (optional Coucou Cloud for remote background Mochis is $9/month on your own Anthropic key).

```json
{
  "hooks": {
    "UserPromptSubmit": [
      { "type": "command", "command": "/path/to/nb-hook --agent my-tool" }
    ]
  }
}
```

See the [full onboarding section in the dossier](https://github.com/haoruilee/awesome-agent-native-services/blob/main/services/agent-harnesses-and-control-planes/coucou.md#how-to-use-agent-onboarding).

## Protocol surface

| Interface | Detail |
|---|---|
| Hook Socket Protocol | Newline-delimited JSON over Unix domain socket (`nb.sock` / `coucou.sock`), Windows named pipe, or SSH tunnel (`COUCOU_SOCKET`) |
| Hook Relays | `nb-hook --agent <name>` (macOS), `coucou-hook` (Linux), `coucou-hook.exe` (Windows) |
| Session Index CLI | `npm install -g coucou-brain` (`brain index`, macOS) |
| Desktop / Mobile UI | macOS, Windows, Linux, iOS, Android native apps |

---

## Verification

Last verified **2026-12-18**.

Sources:
- https://louis-cfm.github.io/coucou/
- https://github.com/Louis-CFM/coucou

<nav class="service-page__nav" aria-label="Service placement">
  <a href="{{ '/categories/agent-harnesses-and-control-planes/' | relative_url }}"><small>Collection</small><strong>← Agent Harnesses &amp; Operator Surfaces</strong></a>
  <a href="{{ '/' | relative_url }}"><small>Index</small><strong>Agent-Native Index →</strong></a>
</nav>
