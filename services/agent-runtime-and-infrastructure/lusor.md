# Lusor

> **"Mobile infrastructure for AI agents"**

| | |
|---|---|
| **Website** | https://lusor.ai |
| **Docs** | https://docs.lusor.ai/llms.txt |
| **GitHub** | https://github.com/lusor-ai/lusor |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | MIT (`lusor-ai/lusor` and `lusor-ai/skills`) |
| **Latest-month signal** | Checked 2026-12-24: [homepage](https://lusor.ai) HTTP 200, H1 "Mobile infrastructure for AI agents"; [docs index](https://docs.lusor.ai/llms.txt) HTTP 200; MCP GET [https://mcp.lusor.ai/mcp](https://mcp.lusor.ai/mcp) 401; [repo](https://github.com/lusor-ai/lusor) MIT, 808 stars, pushed 2026-12-24T21:23:01Z, 30 app skills in `skills/` |
| **Verified at** | 2026-12-24 |

---

## Official Website

https://lusor.ai

Homepage H1: *"Mobile infrastructure for AI agents."* Meta description: *"Deploy real iPhones and Androids in the cloud. Scrape, crawl, map and interact with every screen."* Lusor lets AI agents control a user's own iPhone or Android locally with no account (`npx lusor-ai`, MIT) or over hosted remote MCP (`https://mcp.lusor.ai/mcp`), and offers optional hosted Cloud Phones.

---

## Official Repo

https://github.com/lusor-ai/lusor

MIT: https://github.com/lusor-ai/lusor/blob/main/LICENSE. 808 stars on 2026-12-24, last push 2026-12-24T21:23:01Z. Contains the open-source local runner (`packages/cli`, `packages/local`), TypeScript SDK (`packages/sdk`), Pi extension (`packages/pi`), iOS WebDriverAgent wrapper (`apps/ios-wda`), plugin manifests (`.claude-plugin`, `.cursor-plugin`, `.factory-plugin`), and 30 mobile app skills in `skills/`. Companion public skills catalog (MIT): https://github.com/lusor-ai/skills.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** Local zero-account CLI (`npx lusor-ai`), TypeScript/Python SDK, and hosted Streamable HTTP MCP (`https://mcp.lusor.ai/mcp`). Not a one-URL join.

Local deterministic runs (`--direct` and `--code`) need no Lusor account and no model API key. Android connects over Wi-Fi (`adb connect` and Wireless Debugging), USB `adb`, or Android Emulators; iPhone connects through a Mac with Xcode running WebDriverAgent over a tunnel (`--wda-url`), USB `iproxy`, or iOS Simulators. Hosted remote MCP uses OAuth sign-in or an API key bearer token, with a free entry tier for a user's own phone and optional paid Cloud Phones.

```bash
# Open-source local runner (no Lusor account required)
npx lusor-ai doctor
npx lusor-ai state

# Hosted remote MCP (Streamable HTTP, OAuth or bearer API key)
# https://mcp.lusor.ai/mcp
```

---

## Agent Skills

**Status:** ✅ Available: 30 mobile app skills in `lusor-ai/lusor/skills/` and standalone skills catalog at `lusor-ai/skills`

```bash
npx skills add lusor-ai/skills
```

| Skill | What It Teaches the Agent |
|---|---|
| `lusor-ai/skills` | Connect MCP clients (Claude, Cursor, Codex) to real iPhones and Androids and run `scrape`, `map`, `crawl`, and `interact` workflows |
| `lusor-ai/lusor/skills/*` | 30 app-specific `SKILL.md` guides (Airbnb, Amazon Shopping, Discord, Gmail, Google Maps, Instagram, LinkedIn, Reddit, Slack, Spotify, TikTok, Uber, WhatsApp, X, YouTube, and more) |

---

## MCP

**Status:** ✅ Available: hosted Streamable HTTP MCP server (`ai.lusor/lusor` in the Official MCP Registry)

| Detail | Value |
|---|---|
| **MCP Repo** | Hosted server source is private; open-source local CLI, SDK, Pi extension, and skills live in https://github.com/lusor-ai/lusor |
| **Endpoint** | `https://mcp.lusor.ai/mcp` |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in or bearer API key. GET returned 401 on 2026-12-24 |
| **Scope** | Works with both the user's own iPhone/Android (free entry tier, zero cloud minutes metered) and optional hosted Cloud Phones |
| **Docs** | https://docs.lusor.ai/llms.txt |
| **Compatible Clients** | Claude, ChatGPT, Cursor, Codex, Grok, Hermes, Pi, and any Streamable HTTP MCP client |

---

## What It Does

Lusor gives AI agents programmatic control and structured data extraction on real iPhone and Android apps. One shared interaction engine (`InteractEngine`) assigns generational snapshot refs (`seq`, `e0..eN`) across UI trees and parsed screens so agents can tap, type, scroll, and verify state reliably without brittle coordinate guessing. Developers can run open-source Lusor Local (`npx lusor-ai`, `@lusor/local`) on their own devices without an account, connect an existing agent to their own phone over hosted remote MCP (`https://mcp.lusor.ai/mcp`), or opt into hosted Cloud iPhones and Cloud Androids with `scrape`, `map`, `crawl`, replays, and Live View.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage H1: *"Mobile infrastructure for AI agents."* Repo README: *"Drive real iPhone and Android apps from Claude, ChatGPT, Cursor, Codex, Grok, Hermes, or Pi, or from code with `@lusor/sdk` and `npx lusor-ai`."* Sources: https://lusor.ai and https://github.com/lusor-ai/lusor |
| **Agent-specific primitive** | Generational snapshot refs (`seq` + `e0..eN` with `stale_ref` recovery), `lusor_interact`, `lusor_scrape`, `lusor_map` (`app://` screen graphs), `lusor_crawl`, and `lusor_agent`. |
| **Autonomy-compatible control plane** | Local deterministic `--direct` and `--code` runs need no account or per-tap clicks. Hosted MCP runs autonomous tool calls after one-time OAuth sign-in or bearer API key setup, with optional Live View. |
| **M2M integration surface** | Hosted Streamable HTTP MCP (`https://mcp.lusor.ai/mcp`), `npx lusor-ai` CLI, `@lusor/sdk` (TypeScript), Python SDK, `@lusor/pi-phone-use`, `https://docs.lusor.ai/llms.txt`, and 30 `SKILL.md` files. |
| **Identity / delegation** | Hosted MCP uses account-scoped OAuth sign-in (17 `lusor_*` tools) or bearer API key (24 `lusor_*` tools). Local mode inherits host `adb` or Mac WebDriverAgent permissions and uses no Lusor account. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Snapshot refs (`seq`, `e0..eN`)** | Generational UI tree and parsed screen refs with `stale_ref` protection and live declarative selectors. |
| **`interact` / `agent`** | Direct actions, Playwright-style `code` scripts, or natural-language prompts on a local or cloud phone. |
| **`scrape` / `crawl`** | Extract mobile app screens as Markdown, structured JSON fields, or screenshots across lists and tabs. |
| **`map`** | Index known screens of a mobile app as addressable `app://` routes for fast agent navigation. |

---

## Autonomy Model

1. For local control, run `npx lusor-ai doctor` against an Android device (Wi-Fi, USB `adb`, or emulator) or iPhone (Mac WebDriverAgent over tunnel, USB `iproxy`, or iOS Simulator). No Lusor account is needed.
2. For hosted MCP, connect an MCP client to `https://mcp.lusor.ai/mcp` via OAuth sign-in or a bearer API key.
3. The agent inspects screens via snapshot refs and executes `interact`, `scrape`, `map`, `crawl`, or `agent` calls without per-action human clicks.
4. Optional Cloud Phone sessions run unattended with Live View and replay artifacts; Free entry tier keeps overages off by default and never meters cloud minutes on a user's own phone.

---

## Identity and Delegation Model

- Hosted MCP authenticates with account-scoped OAuth or a bearer API key (`https://mcp.lusor.ai/mcp`). Signed-in OAuth connections expose 17 `lusor_*` tools; API-key connections expose 24.
- Local runs (`npx lusor-ai`, `@lusor/local`) require no Lusor account and inherit the local host's Android `adb` or Mac WebDriverAgent permissions.
- Deterministic local runs need no LLM key; natural-language `--prompt` local runs use the operator's own model provider key.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `npx lusor-ai` (MIT, local zero-account mode + optional cloud mode) |
| SDK | `@lusor/sdk` (TypeScript), Python `lusor` SDK, `@lusor/local`, `@lusor/pi-phone-use` |
| Hosted MCP | `https://mcp.lusor.ai/mcp` (Streamable HTTP, OAuth or bearer API key; registry `ai.lusor/lusor`) |
| Docs index | https://docs.lusor.ai/llms.txt |
| Skills | `npx skills add lusor-ai/skills` and 30 app skills in `https://github.com/lusor-ai/lusor/tree/main/skills` |

---

## Human-in-the-Loop Support

Initial pairing (enabling Android Wireless Debugging or USB debugging, running WebDriverAgent on Mac for iPhone, or completing MCP OAuth sign-in) is a one-time human setup step. During runs, agents execute autonomously without per-tap approval, while an optional Live View lets a person watch or take over.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **VNC or screen mirroring apps** | Built for a human operator with a mouse; no generational UI ref engine, MCP server, or structured app data API. |
| **Raw `adb` / `xcrun` shell scripts** | Low-level device transports with no unified cross-OS UI ref model, `stale_ref` recovery, or `scrape`/`map`/`crawl` abstractions. |
| **Desktop browser automation** | Covers web pages only and cannot drive native iOS and Android apps. |

---

## Use Cases

- **Connect an existing AI agent to your own phone:** Link Claude, ChatGPT, Cursor, Codex, Grok, Hermes, or Pi to your iPhone or Android via `https://mcp.lusor.ai/mcp` or `@lusor/pi-phone-use`.
- **Zero-account local mobile testing and scripting:** Run `npx lusor-ai` and `@lusor/local` against real Android (Wi-Fi, USB, emulator) or iPhone (Mac WebDriverAgent, USB iproxy, simulator) devices.
- **Unattended cloud mobile workflows and app data:** Provision hosted Cloud iPhones and Cloud Androids to `scrape`, `map`, and `crawl` mobile app screens with replays and Live View.
