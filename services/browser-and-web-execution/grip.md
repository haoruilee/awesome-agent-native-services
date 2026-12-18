# Grip (gripui)

> **"Your browser. Your logins. Your agent."**

| | |
|---|---|
| **Website** | https://gripui.com |
| **Docs** | https://gripui.com/docs |
| **GitHub** | https://github.com/DO-SAY-GO/gripui |
| **Skill sheet** | https://gripui.com/skill.md |
| **llms.txt** | https://gripui.com/llms.txt |
| **Classification** | `agent-native` |
| **Category** | [Browser & Web Execution Services](README.md) |
| **License** | Commercial EULA (https://gripui.com/eula); paid licence, no free tier or trial |
| **Disclosure** | Submitted by DOSAYGO, the company that makes Grip |

---

## Official Website

https://gripui.com

---

## Official Repo

https://github.com/DO-SAY-GO/gripui — public releases (binaries with `SHA256SUMS.txt`) and issues. Grip is not open source: the repository hosts releases and docs under a commercial EULA, not source code.

---

## How to Use (Agent Onboarding)

⚠️ **URL onboarding: not available.** Setup installs a local binary and needs a paid licence (https://gripui.com/pricing). An agent cannot join by reading a URL alone. A person installs and activates it once.

```bash
# macOS / Linux (Windows: irm https://gripui.com/install.ps1 | iex)
curl -fsSL https://gripui.com/install.sh | bash

# Teach the agent the skill (writes the skill file into agent directories)
gripui teach

# First page
gripui attach work
gripui go https://example.com
gripui hud
```

The agent loop is `gripui hud` (numbered actions), `gripui do <n>`, `gripui hud` again.

---

## Agent Skills

**Status:** ✅ Available

- Skill sheet: https://gripui.com/skill.md (the output of `gripui skill-md`, CLI 6.5.3)
- Install into agent directories: `gripui teach`

| Skill | What It Teaches the Agent |
|---|---|
| `gripui-cli` | The hud → do → hud loop with numbered refs, forms, tabs and frames, profiles, human handoff, and what to do when a page blocks |

---

## MCP

**Status:** ✅ Available (built in)

```bash
claude mcp add gripui -- gripui mcp
```

| Detail | Value |
|---|---|
| **Command** | `gripui mcp` ("Serve gripui to MCP clients (Claude Code, Codex) on stdio", `gripui mcp --help`) |
| **Transport** | stdio |
| **Setup guide** | https://gripui.com/learn/mcp-real-browser |

---

## What It Does

Grip is a command-line browser tool. It drives Chrome or Firefox installed on the user's machine over CDP and BiDi (`gripui --help`) and returns the live page as text with numbered actions. The agent reads the list, runs one action by number, and reads the list again. Refs reset when the page changes, so the skill sheet says to run `gripui hud` again before the next action.

A named profile keeps sign-ins between runs. A person handles passwords, 2FA and CAPTCHAs; the skill sheet tells the agent to hand off for those, and `gripui human-drives`, `gripui agent-drives` and `gripui pause "<reason>"` carry the handoff. Grip does not bypass site protections (https://gripui.com/llms.txt).

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: "gripui MCP (and the CLI) lets Codex, Claude Code or your favorite agent work in Chrome or Firefox on your machine." (https://gripui.com). The homepage also addresses a human buyer; see the limits below. |
| **Agent-specific primitive** | A numbered action sheet (`gripui hud`) whose refs are valid for the current page epoch (`gripui --help`). Human handoff commands (`human-drives`, `agent-drives`, `pause`). Skill sheet: https://gripui.com/skill.md |
| **Autonomy-compatible control plane** | An agent can run the full loop with no click from a person. Handoff is for credentials, CAPTCHAs, payment secrets and the final purchase action, and that is an instruction in the skill sheet, not a gate Grip enforces. |
| **M2M integration surface** | CLI (`gripui --help`), MCP server over stdio (`gripui mcp`), skill sheet (`gripui skill-md`, `gripui teach`) |
| **Identity / delegation** | Partial. See "Identity and Delegation Model". There is no separate agent identity on the site's side and no permission model. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Numbered action sheet** | `gripui hud` lists the page's actions as numbers; `gripui do <n>` runs one |
| **Named profile** | A directory of cookies and settings; `gripui attach <name>` binds a job to it (`gripui attach --help`) |
| **Profile fork** | `gripui profiles fork <seed> --name <agent>` copies an idle logged-in seed into its own headless, temporary browser, deleted on quit (`gripui profiles --help`) |
| **Human handoff** | `gripui human-drives`, `gripui agent-drives`, `gripui pause "<reason>"` |
| **Tab limit** | `gripui set tab-limit <n>` (1-50, default 15); a command that would open one more tab is refused (`gripui set --help`) |
| **Transcript** | `gripui set logging` turns on a local transcript; `gripui transcript --last <n>` and `--path` read it |

---

## Autonomy Model

```
Person installs Grip and activates a paid licence once
    ↓
Agent runs: gripui attach <profile>      (job takes ownership of the profile)
    ↓
Agent runs: gripui go <url>, then gripui hud
    ↓
Agent runs: gripui do <n>, then gripui hud   (repeat)
    ↓
Site asks for a password, 2FA or CAPTCHA → agent hands off (gripui human-drives)
    ↓
Person acts, then gripui agent-drives returns control
    ↓
Agent finishes, then gripui detach
```

---

## Identity and Delegation Model

Stated as limits, from the maintainer-reviewed answer on https://github.com/haoruilee/awesome-agent-native-services/issues/452:

- **No separate agent identity on the web side.** To a site, the agent is whichever account the profile is signed into. Using an account made for the agent gives the site's own audit log for it; Grip does not create or manage that account.
- **No permission model.** Grip has no per-site or per-domain allow or deny list, and no read-only or confirm-before-act mode that Grip enforces. The handoff rules in the skill sheet are instructions to the agent, not a gate.
- **Local isolation.** One owner per profile at a time: another job cannot attach an owned profile until `gripui detach` or the owning process is proven dead (skill sheet, "attach" section). Jobs are identified by `GRIPUI_JOB_ID` or the terminal/agent thread id. `gripui profiles fork` gives each agent its own browser but copies the seed's logins, so it isolates browsers, not accounts.
- **Local audit.** Each action returns a receipt; `gripui last` and `gripui status` show the latest state; `gripui set logging` writes a local `.jsonl` transcript (`gripui transcript --path`). This entry does not describe the transcript's field contents beyond the path and format.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| CLI | `gripui` (aliases `grip`, `gu`), `--json` output option (`gripui --help`) |
| MCP | `gripui mcp`, stdio |
| Skill | https://gripui.com/skill.md, `gripui teach` |
| Browsers | Chrome and Firefox on the user's machine, over CDP and BiDi; macOS, Linux, Windows |
| Remote browser | `gripui connect browserbox '<login-link>' --engine` drives a BrowserBox browser (https://gripui.com/pricing, "Next step") |

---

## Human-in-the-Loop Support

Built in. `gripui human-drives` hands the browser to a person (a headful browser keeps its page state), `gripui agent-drives` returns it, and `gripui pause "<reason>"` records a checkpoint. The skill sheet tells the agent to hand off for credentials, CAPTCHAs, real payment secrets and the final purchase action. Grip enforces none of these; the agent follows them.

---

## Pricing

Annual subscriptions; AI-provider charges are separate (https://gripui.com/pricing, read 2026-12-18).

| Plan | Price | Covers |
|---|---|---|
| Solo Dev | $129 / year | One developer, local use, up to two of your machines |
| Pro Runner | $499 / year | Headless, CI and production workflows, up to three machines or runners at a time |
| Platform | From $10k / year | Redistribution, bundling, hosted or managed services; signed Platform agreement |

Refundable within 2 days of activation or of a renewal charge. There is no free tier or trial.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Playwright / Selenium** | Scripting libraries a developer writes against; no numbered action sheet, handoff commands or agent skill sheet |
| **Remote browser services (Browserbase, Steel)** | Cloud-hosted sessions; Grip runs the browser on the user's machine |
| **Other local browser tools (ego lite, bb-browser)** | Listed here as peers; they differ in surface, not in category |

---

## Use Cases

- **Logged-in work** — an agent works in a site the person signed into earlier, in a named profile (https://gripui.com/learn/agent-profiles-login-once)
- **Forms** — fill and verify a web form by numbered refs (https://gripui.com/learn/forms)
- **Authenticated downloads** — https://gripui.com/learn/authenticated-downloads
- **Handoff for sign-in** — a person completes login, 2FA or a CAPTCHA, then the agent continues (https://gripui.com/learn/human-login-captcha-handoff)
