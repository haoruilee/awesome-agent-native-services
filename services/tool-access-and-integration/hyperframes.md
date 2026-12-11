# HyperFrames

> **"Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen."**

| | |
|---|---|
| **Website** | https://hyperframes.heygen.com/ |
| **Docs** | https://hyperframes.heygen.com/llms.txt |
| **GitHub** | https://github.com/heygen-com/hyperframes |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/heygen-com/hyperframes?style=social)](https://github.com/heygen-com/hyperframes) |
| **npm** | `hyperframes` |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **License** | Apache-2.0 (public repository; GitHub SPDX Apache-2.0) |
| **Verified at** | 2026-12-04 |
| **Latest-month signal** | Catalog snapshot 2026-12-04: https://hyperframes.heygen.com/ HTTP 200; https://hyperframes.heygen.com/llms.txt HTTP 200; https://github.com/heygen-com/hyperframes HTTP 200 (public, Apache-2.0); https://hyperframes.heygen.com/guides/mcp.md HTTP 200 names production MCP https://mcp.heygen.com/mcp/hyperframes/ ; POST that endpoint without a bearer token returned HTTP 401 `Bearer token required`; resource metadata https://mcp.heygen.com/.well-known/oauth-protected-resource/mcp/hyperframes HTTP 200 |
| **Status** | Apache-2.0 framework plus a beta hosted connector |

---

## Official Website

https://hyperframes.heygen.com/

HeyGen's product docs and `llms.txt` live on this host. The repository homepage field points at the related Studio and community site, https://hyperframes.studio . This listing keeps https://hyperframes.heygen.com/ as the official website.

---

## Official Repo

https://github.com/heygen-com/hyperframes

Public repository, Apache License 2.0. GitHub description: "Open-source AI video editor: edit your own footage, or create and remake any video with Claude Code, Codex or the free Studio app. Write HTML, render MP4. By HeyGen."

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Agent Skill, then local render or the hosted connector

Local coding agents need Node.js 22.19+ and FFmpeg:

```bash
npx skills add heygen-com/hyperframes
```

Then ask the agent to make a video. Local preview and MP4 render:

```bash
npx hyperframes init my-video
npx hyperframes preview
npx hyperframes render
```

Hosted connector (HeyGen sign-in; the guide marks this path beta). Production address:

```text
https://mcp.heygen.com/mcp/hyperframes/
```

Guide: https://hyperframes.heygen.com/guides/mcp.md

⚠️ The local path is an install that needs Node.js and FFmpeg. The hosted path needs a person to sign in with HeyGen. Neither path is a one-step join from a document alone.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add heygen-com/hyperframes
```

The README tells the agent to pick Core Skills, then `npx hyperframes skills update` when the registry blob lags `main`. Skills named in the README include `/hyperframes`, `/style-sampling`, `/reverse-any-video`, `/slideshow`, `/figma`, and `/remotion-to-hyperframes`. A separate community pack lives at https://github.com/heygen-com/hyperframes-community-skills ; the README says to review it before use.

---

## MCP

**Status:** ✅ Available — hosted connector, HeyGen account required

| Detail | Value |
|---|---|
| **Endpoint** | `https://mcp.heygen.com/mcp/hyperframes/` |
| **Transport** | Hosted HTTP. POST without a bearer token returned HTTP 401 |
| **Auth** | HeyGen account. `WWW-Authenticate` points at https://mcp.heygen.com/.well-known/oauth-protected-resource/mcp/hyperframes |
| **Guide** | https://hyperframes.heygen.com/guides/mcp.md |
| **What the guide says** | Chat products call HyperFrames creation and rendering tools through the HeyGen account, without the local CLI |
| **Hosts named in the guide** | Claude connector directory, ChatGPT custom MCP (Business, Enterprise, and Edu), Grok custom connector |
| **Local alternative** | Skills plus `npx hyperframes` on Node.js 22.19+ and FFmpeg |

---

## What It Does

HyperFrames is HeyGen's open-source video editor for people and agents. The README's own lines are "The open-source AI video editor: create, edit, remake." and "Write HTML. Render video. Built for agents."

Under that, it is an Apache-2.0 framework that turns HTML, CSS, JavaScript, media, and seekable animations into MP4. The renderer seeks each frame in headless Chrome and encodes with FFmpeg, so the same input produces the same video. Coding agents edit the video by rewriting that project, using the published skills, instead of driving a timeline GUI. The Studio app (https://hyperframes.studio) is the no-code editor, with a free plan and a paid Pro plan; the same repository is the rendering core those hosted flows sit on.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | README: "Write HTML. Render video. Built for agents." GitHub description names Claude Code, Codex, and the Studio app in one product sentence — https://github.com/heygen-com/hyperframes |
| **Agent-specific primitive** | A code project (HTML/CSS/JS) that renders a deterministic MP4, plus installable skills so a coding agent edits the composition by changing code. The hosted connector is a separate creation/render surface on a HeyGen account — https://hyperframes.heygen.com/guides/mcp.md |
| **Autonomy-compatible control plane** | After Node.js, FFmpeg, and the skills install, the agent can init, preview, and render without a per-frame click path. Hosted rendering still needs one HeyGen sign-in. The guide says the hosted path is beta |
| **M2M integration surface** | `npx skills add heygen-com/hyperframes`, `npx hyperframes` CLI, hosted MCP, and https://hyperframes.heygen.com/llms.txt |
| **Identity / delegation** | Hosted MCP is the signed-in HeyGen account (Bearer; unauthenticated POST is HTTP 401). Local CLI and skills run as the operator on that machine. This listing does not claim a separate per-agent wallet |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **HTML composition** | Video is a project of HTML, CSS, JavaScript, and media, not a flattened one-shot file |
| **Deterministic render** | Headless Chrome seeks frames; FFmpeg encodes MP4; the same input produces the same video |
| **Agent skills** | `npx skills add heygen-com/hyperframes` installs the core editing skills |
| **Local CLI** | `npx hyperframes init`, `preview`, and `render` |
| **Hosted MCP** | `https://mcp.heygen.com/mcp/hyperframes/` for chat hosts, after HeyGen auth |
| **Studio app** | Free desktop/web editor at hyperframes.studio; Pro adds paid generation. Related site, not the docs home used above |

---

## Autonomy Model

1. Install the skills with `npx skills add heygen-com/hyperframes` on a machine that has Node.js 22.19+ and FFmpeg, or connect the hosted MCP and complete HeyGen sign-in once.
2. The agent writes or edits the HTML composition, or asks the hosted connector to create and revise a video.
3. Local `npx hyperframes render` encodes the MP4. Hosted mode renders in the cloud and returns the video to the chat.
4. Further edits are more code or more connector turns. The README's examples are a bigger title, a faster cut, or new captions, applied to the existing project.

---

## Identity and Delegation Model

- **Hosted MCP** uses the person's HeyGen account. A POST with no bearer token is rejected (`Bearer token required`), and the resource metadata URL is the OAuth protected-resource document for `/mcp/hyperframes`.
- **Local skills and CLI** run as the OS user who installed Node.js and FFmpeg. There is no separate agent principal in that mode.
- **Plan and workspace gates** are the host's: the guide says ChatGPT custom MCP is for Business, Enterprise, and Edu, and that each host decides which roles can add the connector.
- Revocation is disconnecting the connector or stopping the local process. This is delegated user auth, not an independent agent identity.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **Agent Skill** | `npx skills add heygen-com/hyperframes` |
| **CLI** | `npx hyperframes init` / `preview` / `render` (Node.js 22.19+, FFmpeg) |
| **MCP** | `https://mcp.heygen.com/mcp/hyperframes/` |
| **Docs index** | https://hyperframes.heygen.com/llms.txt |
| **MCP guide** | https://hyperframes.heygen.com/guides/mcp.md |

---

## Human-in-the-Loop Support

HeyGen sign-in, connector install, and any paid Studio Pro choice are human steps. After that, local render loops and hosted chat revisions run without a per-frame approval click. The guide tells the person to name HyperFrames in the chat so the host uses the connector. The Studio app remains a human editor for the same kind of project.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A traditional timeline editor** | The agent has a GUI, not a skill-backed HTML project plus a documented render CLI and hosted connector |
| **A one-shot text-to-video API** | Returns a flattened clip. HyperFrames keeps a project the agent can change down to the frame by editing code |
| **Remotion alone** | The README compares the two: both use headless Chrome and FFmpeg; Remotion's bet is React components, HyperFrames' bet is plain HTML for humans and agents, with HeyGen's skills and hosted connector |

---

## Use Cases

- **Coding-agent edits** — Claude Code, Codex, or Cursor rewrite an HTML composition and render an MP4 locally
- **Remake and restyle** — skills such as `/reverse-any-video` and `/style-sampling`, as named in the README
- **Chat-hosted creation** — Claude, ChatGPT, or Grok call the HeyGen connector after one sign-in
- **Repeatable motion graphics** — captions, slideshows, and Figma-sourced motion through the published skills
- **Same-input renders** — deterministic frame capture for a project the agent can diff in git
