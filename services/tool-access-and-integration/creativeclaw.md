# CreativeClaw

> **"The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation."**

| | |
|---|---|
| **Website** | https://creativeclaw.co/ |
| **Docs** | https://creativeclaw.co/llms.txt |
| **GitHub** | https://github.com/CreativeClawCo/creative-claw-marketplace |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **License** | Proprietary hosted service. The marketplace repository has no LICENSE file (GitHub license API HTTP 404) |
| **Verified at** | 2026-12-04 |
| **Latest-month signal** | Catalog snapshot 2026-12-04: https://creativeclaw.co/ HTTP 200; https://creativeclaw.co/llms.txt HTTP 200 (tagline above); https://creativeclaw.co/developers/ HTTP 200; GET https://app.creativeclaw.co/mcp HTTP 405; POST initialize HTTP 401 Unauthorized; https://app.creativeclaw.co/.well-known/oauth-protected-resource/mcp HTTP 200 with authorization server https://clerk.creativeclaw.co ; https://github.com/CreativeClawCo/creative-claw-marketplace HTTP 200 |
| **Status** | Proprietary hosted MCP. Not open source |

---

## Official Website

https://creativeclaw.co/

`llms.txt` describes CreativeClaw as an AI media generation app and remote MCP server: one account gives assistants image, video, speech, editing, asset, character, and brand tools. The developers page is https://creativeclaw.co/developers/ and is not the docs cell for this listing.

---

## Official Repo

https://github.com/CreativeClawCo/creative-claw-marketplace

The official site points at this repository as the skill and marketplace pack: `npx skills add CreativeClawCo/creative-claw-marketplace` on https://creativeclaw.co/llms.txt and on https://creativeclaw.co/developers.md , and `codex plugin marketplace add CreativeClawCo/creative-claw-marketplace` for Codex. The repository homepage is https://creativeclaw.co .

There is no public core server source. The hosted MCP implementation is proprietary. This repository is the skill pack (plugins, skill variants, and client manifests). It is not the server, and it does not ship a LICENSE file.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP

Remote Streamable HTTP. A person completes Google sign-in through Clerk before tools will run.

```text
https://app.creativeclaw.co/mcp
```

ChatGPT app endpoint, as documented on `developers.md`:

```text
https://app.creativeclaw.co/mcp/chatgpt
```

Claude plugin directory: https://claude.ai/customize/plugins/id/3b9e3067-1092-46a5-b613-f52ddf9476ca@anthropic-plugin-directory

⚠️ Google / Clerk sign-in in a browser, or the host's plugin connect dialog. Not a one-step join from a document alone.

---

## Agent Skills

**Status:** ✅ Available — marketplace skill pack

```bash
npx skills add CreativeClawCo/creative-claw-marketplace
```

That command is the skill line on https://creativeclaw.co/llms.txt and https://creativeclaw.co/developers.md . Codex: `codex plugin marketplace add CreativeClawCo/creative-claw-marketplace`, then `codex plugin add creative-claw@creative-claw-marketplace`. The pack teaches the assistant how to call the hosted tools. It is not the server source.

---

## MCP

**Status:** ✅ Available — remote Streamable HTTP, OAuth

| Detail | Value |
|---|---|
| **Endpoint** | `https://app.creativeclaw.co/mcp` |
| **ChatGPT app** | `https://app.creativeclaw.co/mcp/chatgpt` |
| **Transport** | Streamable HTTP. GET returned HTTP 405 (`SSE is not supported in stateless mode`). POST `initialize` without a token returned HTTP 401 |
| **Auth** | OAuth 2.1 + PKCE. Authorization server https://clerk.creativeclaw.co . Scopes `profile` and `email`. Developers page says not to request `openid` |
| **Resource metadata** | https://app.creativeclaw.co/.well-known/oauth-protected-resource/mcp |
| **Sign-in** | Google, through the host's connect dialog |
| **Tools** | `developers.md` lists 56 tools. Generation entry points include `generate_image`, `generate_video`, and `generate_speech`. Async work returns a job id for `check_job` |
| **OpenAPI** | https://creativeclaw.co/openapi.json |

---

## What It Does

CreativeClaw is a hosted media studio that runs inside Claude, ChatGPT, Codex, and OpenClaw. The `llms.txt` tagline is: "The AI media studio inside Claude, ChatGPT, Codex, and OpenClaw. Generate images, video, and audio with leading AI models without leaving the conversation."

The agent calls a remote MCP server on the signed-in account. Image, video, and speech jobs use the models CreativeClaw exposes (the developers page defaults Nano Banana for images, Gemini Omni Flash for video, and ElevenLabs for speech). Results stay in that account's library. The product is proprietary. The public GitHub repository is the skill pack the docs tell you to install, not a source release of the server.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | `llms.txt` tagline places the studio inside Claude, ChatGPT, Codex, and OpenClaw, and says to generate media without leaving the conversation — https://creativeclaw.co/llms.txt |
| **Agent-specific primitive** | A remote MCP tool list for generation and editing (`generate_image`, `generate_video`, `generate_speech`, templates, characters, brand assets) plus `check_job` for async video. Live schemas come from `tools/list` and `get_model_params`, not from a human media app's export button |
| **Autonomy-compatible control plane** | After one Google / Clerk connect, the assistant calls tools and polls jobs without a per-render click. Credits on the account bound the spend. `llms.txt` says unauthenticated generation is not a fit |
| **M2M integration surface** | `https://app.creativeclaw.co/mcp`, the ChatGPT app URL, OpenAPI, `llms.txt`, and `npx skills add CreativeClawCo/creative-claw-marketplace` |
| **Identity / delegation** | Clerk OAuth on the person's CreativeClaw account. Scopes are `profile` and `email`. The agent spends that account's credits. This is delegated user OAuth, not a separate agent wallet |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Remote MCP** | `https://app.creativeclaw.co/mcp` (ChatGPT app: `/mcp/chatgpt`) |
| **generate_image / generate_video / generate_speech** | Account-billed generation. Video is async |
| **check_job** | Poll an async job id |
| **Characters, templates, brand** | Saved library objects the same account reuses |
| **Skill pack** | `CreativeClawCo/creative-claw-marketplace` |
| **Credits** | `llms.txt`: new accounts start with 100 free credits; further use is paid credits on the account |

---

## Autonomy Model

1. A person installs the plugin or adds the MCP URL and signs in with Google through Clerk.
2. The assistant reads `tools/list` and `get_model_params` instead of guessing a REST path. `llms.txt` says not to invent REST paths.
3. It calls `generate_image`, `generate_video`, `generate_speech`, or an edit tool. Async calls return a job id.
4. It polls `check_job` until the asset is ready and the host can show it.
5. Credit balance and the OAuth session stop the loop. Disconnecting the connector stops it.

---

## Identity and Delegation Model

- **Clerk OAuth** at https://clerk.creativeclaw.co . Protected resource: https://app.creativeclaw.co/.well-known/oauth-protected-resource/mcp . The resource document names that authorization server.
- **Scopes** documented on the developers page: `profile` and `email` only.
- **Account boundary.** Jobs, characters, templates, and credits belong to the signed-in CreativeClaw account. The agent does not get its own wallet in the docs.
- **No public server source.** Operators cannot audit the MCP implementation from the marketplace repo. Treat the hosted service as proprietary.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `https://app.creativeclaw.co/mcp` and `https://app.creativeclaw.co/mcp/chatgpt` |
| **OAuth** | Clerk, PKCE, https://creativeclaw.co/auth.md |
| **OpenAPI** | https://creativeclaw.co/openapi.json |
| **Docs index** | https://creativeclaw.co/llms.txt |
| **Developers** | https://creativeclaw.co/developers.md |
| **Skill pack** | `npx skills add CreativeClawCo/creative-claw-marketplace` |

---

## Human-in-the-Loop Support

Google sign-in, plugin install, and paying for credits are human. The developers page walks through Claude, ChatGPT, Claude Code, and Codex connect dialogs. After the connector is authorized, generation and `check_job` polling run without another approval click. A person can disconnect the plugin. Failed server-side generations are described on `llms.txt` as refunded credits, which is an account policy, not an approval gate.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A model provider's own web app** | The person leaves the assistant, manages API keys, and downloads files. CreativeClaw's contract is MCP tools on one OAuth account inside the chat |
| **Pasting a prompt into a GUI video tool** | No `tools/list`, job polling, or account-scoped character library for the assistant |
| **The marketplace repo alone** | Skill markdown cannot render media. The server that does is hosted and proprietary |

---

## Use Cases

- **In-chat stills and clips** — generate or edit images and video from Claude, ChatGPT, Codex, or OpenClaw
- **Voiceover** — speech on the same account, without a separate provider key in the prompt
- **Recurring characters** — reuse a saved Character across scenes
- **Brand layouts** — HTML or template renders tied to the account's theme
- **Async video** — start a job and poll `check_job` until the MP4 is ready
