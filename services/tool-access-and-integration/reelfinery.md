# Reelfinery

> **"One sentence in. A finished film out."**

| | |
|---|---|
| **Website** | https://reelfinery.com/ |
| **Docs** | https://reelfinery.com/developers.md |
| **GitHub** | https://github.com/lizhenhub/reelfinery-mcp |
| **Classification** | `agent-native` |
| **Category** | [Tool Access & Integration Services](README.md) |
| **Funding / Compliance** | Self-nominated by the service operator; no external funding. Proprietary hosted service; the public MCP client/skill repository is MIT. |
| **Verified at** | 2026-12-19 |
| **Status** | Hosted MCP, 59 tools, 11 installable agent skills. Account-scoped delegation (see Identity and Delegation Model). |

---

## Official Website

https://reelfinery.com/

`llms.txt` describes the service as "59 hosted AI media tools over one MCP endpoint: text/image-to-video, image generation, 251 named voices, music, sound effects, talking avatars, and text/image-to-3D. Finished MP4/PNG/WAV/GLB files are delivered as URLs. Pay-per-use credits; only successful generations are charged. New accounts get 100 free credits, no card required." — https://reelfinery.com/llms.txt

The human web Studio is a secondary surface. The official machine-readable files point agents to the MCP endpoint, the REST tool surface and the installable skills as the primary integration path.

---

## Official Repo

https://github.com/lizhenhub/reelfinery-mcp

This is the public MCP client, skill pack and manifests (MIT). The hosted generation pipeline and billing service are proprietary and are not in this repository. The official MCP Registry record is `com.reelfinery/reelfinery` at https://registry.modelcontextprotocol.io .

---

## How to Use (Agent Onboarding)

**Interaction pattern:** MCP, with a documented URL onboarding step.

⚠️ **URL onboarding is not a zero-human join.** An agent can read the machine-readable setup document and act on it:

```text
Read https://reelfinery.com/SKILL.md and follow the instructions to connect Reelfinery, quote first with estimate_generation, and never generate without showing the cost.
```

A person must first create an account (100 free credits, no card) and then either paste an `rfk_` key into the MCP host or complete the OAuth consent screen in the host's connect dialog. The document is machine-readable; the credential is account-scoped. This entry is therefore marked ⚠️ rather than ⭐.

MCP host setup (Claude Code example):

```bash
claude mcp add --transport http reelfinery https://reelfinery.com/mcp
```

Skills CLI:

```bash
npx skills add lizhenhub/reelfinery-mcp
```

---

## Agent Skills

**Status:** ✅ Available — 11 installable skills

```bash
npx skills add lizhenhub/reelfinery-mcp
```

Verified with the skills CLI on 2026-12-18; listing: https://skills.sh/lizhenhub/reelfinery-mcp . The self-installing one-line skill is served at https://reelfinery.com/SKILL.md .

| Skill | What It Teaches the Agent |
|---|---|
| `reelfinery` | Full director workflow: 35 use cases, free script/storyboard planning, quote-first approval, consent gates, 18 scene references |
| `reelfinery-video` | Text/image-to-video and video extension jobs with async polling |
| `reelfinery-product-ad` | Product photo to localized ad video |
| `reelfinery-ugc-reels` | Short-form UGC / Reels / TikTok output |
| `reelfinery-film` | Multi-shot cinematic film assembly |
| `reelfinery-voiceover` | Named-voice speech generation and audition |
| `reelfinery-dubbing` | Video dubbing, lip-sync and language localization |
| `reelfinery-image-edit` | Image generation and instruction-based editing |
| `reelfinery-avatar` | Talking-avatar / presenter clips |
| `reelfinery-music-sfx` | Music and sound effects |
| `reelfinery-3d` | Text/image-to-3D GLB output |

---

## MCP

**Status:** ✅ Available — remote Streamable HTTP

| Detail | Value |
|---|---|
| **Endpoint** | `https://reelfinery.com/mcp` |
| **Transport** | Streamable HTTP, remote hosted, nothing to install locally |
| **Auth** | OAuth 2.0 dynamic client registration + PKCE (`S256`, public clients), or `Authorization: Bearer rfk_...` API key |
| **Discovery** | `/.well-known/mcp.json`, `/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource`, `/mcp/server-card`, `/.well-known/agent-card.json`, `/.well-known/ai-catalog.json`, `/status.json` |
| **Tools** | 59 hosted tools; live count published in `/status.json`. Free tools include `estimate_generation`, `route_model`, `list_voices`, `preview_voice`, `upload_asset`, `get_job_status`, `list_jobs`, `get_credits_balance`, `get_usage_report` |
| **Anonymous access** | `POST initialize` without a token returned HTTP 200 on 2026-12-19 (discovery is anonymous); paid `tools/call` requires a credential |
| **Compatible clients** | Claude, Claude Code, ChatGPT custom connectors, Cursor, Windsurf, n8n, and other Streamable HTTP MCP hosts |

---

## What It Does

Reelfinery is a hosted media-generation tool layer for agents. Instead of calling a raw video or image model and assembling the output, an agent discovers 59 tools over one MCP endpoint, quotes a job with a free tool, generates it, polls an async job, and receives a finished MP4 / PNG / WAV / GLB URL. Outputs include text/image-to-video, image generation and editing, 251 named voices across 8 providers, voice cloning, music, sound effects, talking avatars, lip-sync, transcription and text-to-3D.

Billing is 1 credit = $0.01, 100 free credits at signup without a card, credits never expire, and **only successful generations are charged** — failed or timed-out jobs cost zero. The same engine is exposed as a small REST surface for Zapier and automation: `GET /api/v1/me`, `GET /api/v1/tools`, `POST /api/v1/call`. Full developer reference: https://reelfinery.com/developers.md .

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Reelfinery is a paid MCP server. Connect any MCP client to `https://reelfinery.com/mcp` ... Agents should call the free `estimate_generation` tool before any paid generation to quote exact credits + USD." — https://reelfinery.com/llms.txt . The server card publishes `agentSetup.oneLinePrompt` for a one-sentence setup — https://reelfinery.com/.well-known/mcp.json |
| **Agent-specific primitive** | `estimate_generation` takes a tool name plus the caller's planned arguments and returns exact credits, exact USD and whether the balance covers the job. It renders nothing and costs nothing. Paid generation is charged only on success. A human gallery has no tool-name-plus-args budget gate — https://reelfinery.com/developers.md |
| **Autonomy-compatible control plane** | With a Bearer key or OAuth token, an agent can discover tools, quote, generate, poll `get_job_status` and receive the artifact without a human clicking each step. Constraints: free quote tool, account credit balance, success-only charging, and consent gates on voice cloning / likeness features — https://reelfinery.com/auth.md |
| **M2M integration surface** | Remote MCP at `/mcp`; REST at `/api/v1/me`, `/api/v1/tools`, `/api/v1/call`; machine-readable docs at `/llms.txt`, `/llms-full.txt`, `/developers.md`, `/auth.md`, `/pricing.md`; `npx skills add lizhenhub/reelfinery-mcp` |
| **Identity / delegation** | OAuth 2.0 DCR + PKCE issues a public `client_id`; the authorizing account is billed. API keys are account-scoped and rotatable. Per-account usage ledger via `get_usage_report`. **Honest boundary: delegation is account-scoped, not agent-scoped — there is no separate agent identity token or agent wallet.** See Identity and Delegation Model below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **`estimate_generation`** | Free quote: exact credits + USD for the intended tool and planned args, plus balance check |
| **Remote MCP tool catalog** | 59 hosted tools; `tools/list` is the live source of truth, offline catalog in `/llms-full.txt` |
| **Async job + `get_job_status`** | Long jobs return an id; the agent polls until the artifact URL appears |
| **Success-only charging** | Failed or timed-out jobs cost 0 credits; `get_credits_balance` / `get_usage_report` give an audit trail |
| **Self-installing skill** | `Set up https://reelfinery.com/SKILL.md` — the agent reads the setup document, connects the MCP server and loads cost guardrails |
| **Consent gates** | Voice cloning and likeness features require explicit consent before use |

---

## Autonomy Model

1. A person creates an account once (100 free credits, no card) and supplies a Bearer key or completes the OAuth consent screen in the host's connect dialog.
2. The agent connects to `https://reelfinery.com/mcp` and calls `tools/list` (anonymous discovery is available; paid calls require the credential).
3. It calls `estimate_generation` with the intended tool and planned args, then shows the quote to the user before spending.
4. It calls the chosen generation tool; long jobs return a job id.
5. It polls `get_job_status` until the finished MP4 / PNG / WAV / GLB URL appears and returns that URL.
6. Spending stops at the account credit balance; failed jobs are not charged. Disconnecting the connector or rotating the key stops the loop.

---

## Identity and Delegation Model

- **Two machine credentials.** A static `Authorization: Bearer rfk_...` API key tied to one account, rotatable from `/account/`; or OAuth 2.0 dynamic client registration (`POST /oauth/register`, public client, no secret) plus `GET /oauth/authorize`, `POST /oauth/token`, `S256` PKCE, scopes `mcp`, bearer header. Metadata: https://reelfinery.com/.well-known/oauth-authorization-server .
- **Account-scoped delegation — stated plainly.** The authorized account is always the billed account, and the agent spends that account's credits. **Reelfinery does not currently mint a separate per-agent identity token or per-agent wallet.** This listing should not be read as claiming agent-owned identity; delegation is delegated-user authority scoped to a human's account, which is what the maintainer's updated criteria permit when documented honestly.
- **Audit trail.** `get_usage_report` returns usage for the account; OAuth registrations record client IDs. The browser session cookie is only for sign-in and consent, not an MCP credential — https://reelfinery.com/auth.md .
- **Consent boundary.** Voice cloning and likeness features carry consent gates. Public client registration does not itself grant credits.
- **Human control.** The account owner can rotate the key, disconnect the connector, or stop at the credit balance. There is no public key-revocation API.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| **MCP** | `https://reelfinery.com/mcp` — Streamable HTTP, 59 tools |
| **REST** | `GET /api/v1/me`, `GET /api/v1/tools`, `POST /api/v1/call` |
| **OAuth** | DCR + PKCE (`S256`), scopes `mcp`; `/.well-known/oauth-authorization-server`, `/.well-known/oauth-protected-resource` |
| **Discovery** | `/.well-known/mcp.json`, `/mcp/server-card`, `/.well-known/agent-card.json`, `/.well-known/ai-catalog.json`, `/status.json` |
| **Machine-readable docs** | `/llms.txt`, `/llms-full.txt`, `/developers.md`, `/auth.md`, `/pricing.md` |
| **Agent Skills** | `npx skills add lizhenhub/reelfinery-mcp` (11 skills); `Set up https://reelfinery.com/SKILL.md` |
| **Official Registry** | `com.reelfinery/reelfinery`, https://registry.modelcontextprotocol.io |

---

## Human-in-the-Loop Support

One human step is required before the agent can spend: account signup plus either pasting an API key or completing the host's OAuth consent screen. The published skill instructs the agent to write scripts and storyboards (free), present the `estimate_generation` quote, and get approval before a paid call; this is a host/skill-level policy, not an MCP-enforced approval gate. After the credential is configured, generation and job polling run without another click. A person can disconnect the connector or rotate the key at any time.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A raw model video/image API** | Bills by attempt, has no agent-facing quote/budget gate, no consent semantics, no tool-discovery or skill onboarding, and returns model objects the caller must assemble |
| **A human-facing video GUI / Studio** | Requires browser clicks and produces downloads instead of `tools/list`, async job ids and artifact URLs an agent can consume |
| **A generic iPaaS / agent builder (Zapier, Make, n8n, Flowise)** | Human-configured workflows; these are integration platforms, not the media tool layer that can be discovered and invoked at runtime. Reelfinery publishes a Zapier integration and an n8n verified node as distribution surfaces, not as its primary interface |
| **A prompt pasted into a chat UI** | No machine-readable pricing, no account-scoped audit trail, no job polling contract |

---

## Use Cases

- **Product photo to video** — turn one product image into a finished ad clip without leaving the assistant
- **UGC / Reels** — short-form vertical clips with voiceover and captions
- **Multi-shot film** — assemble a storyboard into a single finished MP4
- **Voiceover and dubbing** — named voices, localization and lip-sync on the same account
- **Still image generation and editing** — product shots and instruction-based edits
- **Talking avatars** — presenter clips from a script
- **Music and sound effects** — bed and effects for the finished cut
- **Text/image-to-3D** — GLB output for product and game assets
- **Cost-controlled batch work** — quote every job first, let the credit balance be the hard stop
