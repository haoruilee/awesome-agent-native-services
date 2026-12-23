# Mario Radar

> **"Mario Radar: security alerts for the tools your code depends on"**

| | |
|---|---|
| **Website** | https://marioradar.com |
| **Docs** | https://marioradar.com/skill.md |
| **GitHub** | https://github.com/SimplibotAI/mario-plugin |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/SimplibotAI/mario-plugin?style=social)](https://github.com/SimplibotAI/mario-plugin) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | MIT (plugin, CLI and skill); the hosted service is not open source |
| **Interest disclosure** | Maintainer-submitted: the proposer (GitHub `Iliesseu28`) builds Mario Radar and used AI assistance to prepare this entry, disclosed on [issue #543](https://github.com/haoruilee/awesome-agent-native-services/issues/543). |
| **Latest-month signal** | Checked 2026-12-22 (UTC): [homepage](https://marioradar.com), [skill.md](https://marioradar.com/skill.md), [start guide](https://marioradar.com/start), [llms.txt](https://marioradar.com/llms.txt), [repository](https://github.com/SimplibotAI/mario-plugin) and [skills.sh listing](https://www.skills.sh/simplibotai/mario-plugin) returned HTTP 200. Public repo, default branch `main` at `96cb0b0`, latest release `v1.0.18`, MIT. The public MCP endpoint answered `tools/list` with 3 tools. |
| **Verified at** | 2026-12-22 |

Disclosure: this entry was prepared by the maker of Mario Radar (GitHub `Iliesseu28`) with AI assistance, following the maintainer ✅ Go on [issue #543](https://github.com/haoruilee/awesome-agent-native-services/issues/543).

---

## Official Website

https://marioradar.com

---

## Official Repo

https://github.com/SimplibotAI/mario-plugin

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `URL onboarding + CLI + MCP + Agent Skill`. ⚠️ The survey and the list work without an account, but synced project alerts need a Mario account and its API key, created by the human.

**URL onboarding (⚠️ account and API key required for synced alerts):**

```text
Check my project: https://marioradar.com/start
```

The agent reads the page, installs the `mario` command, surveys the project read-only and writes `mario/tools.md`. It then asks the human for the key (typed by the human with `mario login`, never by the agent) and for their OK before anything is sent.

**CLI:**

```bash
curl -fsSL https://marioradar.com/install | sh   # small Python files in ~/.local/share/mario, launcher in ~/.local/bin
mario connect /path/to/project                    # survey, list, sending (after the human's OK) and alert check
mario alerts                                      # what each alert asks of this project
mario exposed                                     # was this project hit by a compromise
```

**Public MCP without an account (read-only):** `https://marioradar.com/mcp/public` (Streamable HTTP).

---

## Agent Skills

**Status:** ✅ Available. `mario` skill, listed on [skills.sh](https://www.skills.sh/simplibotai/mario-plugin).

```bash
npx skills add SimplibotAI/mario-plugin
```

| Skill | What It Teaches the Agent |
|---|---|
| `mario` | Survey the project's outside tools (online services, platforms, packages), write `mario/tools.md`, link each tool to the human's Mario account after their OK, check each alert against the code, fix what the human agrees to, and tick the alert sheet |

Source: [skill.md](https://marioradar.com/skill.md). The plugin for Claude Code (`/plugin marketplace add SimplibotAI/mario-plugin` then `/plugin install mario@mario`) also ships for OpenCode, Antigravity and GitHub Copilot CLI. The `npx skills add` command itself was not executed while preparing this dossier.

---

## MCP

**Status:** ✅ Available. One public read-only endpoint and one keyed endpoint.

| Detail | Value |
|---|---|
| **Public endpoint** | `https://marioradar.com/mcp/public` (Streamable HTTP, no account): `mario_check_packages` (exact package versions against OSV.dev), `mario_check_updates` (latest stable versions on npm, PyPI, crates.io, Go proxy, RubyGems, Packagist), `mario_service_breach` (what Mario's public page says about one online service) |
| **Keyed endpoint** | `https://marioradar.com/mcp` (account API key `mario_...`): `mario_connect`, `mario_alerts`, `mario_verdict`, `mario_exposed`, `mario_find_service`, `mario_badge`, alert channel tools |
| **Local server** | Shipped with the CLI; `mario mcp --config` prints the lines to add to the assistant's settings |
| **Compatible Clients** | Any Streamable HTTP or stdio MCP client; the plugin wires it into Claude Code |

---

## What It Does

Mario Radar watches the outside tools a software project depends on (online services, platforms, packages) and warns when one of them has a known flaw, was breached or is down, with the steps to take. The coding agent builds and keeps the project's list of tools, Mario matches each row to an alert sheet of its catalogue, and the agent checks each alert against the code, applies the fixes the human agrees to, and records what it did on the sheet.

**Honest boundaries:** Mario relays public sources (vendor status pages, advisories, OSV.dev, news); it does not discover flaws itself. Matching a row to a sheet is by name, and the agent confirms or corrects each proposal. The hosted service is a free public beta with limits (2 projects, 100 tools per project). There is no separate credential per agent: one key per account.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "Mario is built for agents: your human follows nothing. You keep the list, read the alerts and apply the fixes they agree to." (https://marioradar.com/skill.md). "Mario is built to be driven by an agent: its human follows no updates and keeps no list." (https://marioradar.com/start) |
| **Agent-specific primitive** | An alert sheet matched to the project's own list of tools: the agent reads it, checks exposure against the code (`mario exposed`, `mario_verdict`), and records the outcome on the sheet. The project list `mario/tools.md` is written and kept by the agent (https://marioradar.com/skill.md) |
| **Autonomy-compatible control plane** | The agent runs the survey, syncs the list, reads alerts and closes them without a browser. Stops for the human are written in the skill: which project, the survey, the key and the sending, and each fix (https://marioradar.com/skill.md) |
| **M2M integration surface** | Public and keyed MCP, JSON API with OpenAPI (https://marioradar.com/openapi.json), CLI (`mario connect`, `mario sync`, `mario alerts`, `mario exposed`), `SKILL.md`, plugin, git hook and CI check |
| **Identity / delegation** | Account-scoped API key; an action is attributed to the account and its project. The key is typed by the human (`mario login`) and never printed back. No per-agent credential (stated above) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Project tool list** | `mario/tools.md`, written by the agent from a read-only survey, one row per outside tool |
| **Alert sheet** | One incident or flaw on one tool, with the steps to take; the agent ticks it once handled |
| **Exposure check** | `mario exposed` / `mario_verdict`: was this project hit, judged against its own code and versions |
| **Package check** | Exact versions against OSV.dev and the public registries, available without an account |

---

## Autonomy Model

```text
Human: "Check my project: https://marioradar.com/start"
    ↓
Agent installs the mario command and surveys the project (read-only)
    ↓
Agent writes mario/tools.md
    ↓
Human types the key (mario login) and agrees to send the list
    ↓
Agent links each tool, confirms or corrects Mario's matches
    ↓
Alert arrives → agent checks it against the code → proposes the fix
    ↓
Human agrees → agent fixes and ticks the sheet
```

---

## Identity and Delegation Model

- **Account key only:** one `mario_...` key per account, read from `~/.config/mario/key` or `MARIO_API_KEY`; no per-agent token.
- **Project scoping:** each project has a stable id written in `mario/tools.md`; alerts are scoped to the project's own list.
- **Human stops:** the human gives the key, agrees to the first sending, and agrees to each fix.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | Public `https://marioradar.com/mcp/public` (no account) and keyed `https://marioradar.com/mcp` |
| REST | JSON API, https://marioradar.com/docs and https://marioradar.com/openapi.json |
| CLI | `mario connect`, `mario scan`, `mario sync`, `mario alerts`, `mario exposed`, `mario hooks` |
| Agent Skill | https://marioradar.com/skill.md; `npx skills add SimplibotAI/mario-plugin` |

---

## Human-in-the-Loop Support

The human creates the account and its key, agrees before the first list is sent, and agrees to each fix. Alerts can also reach the human by mail or chat channels, configured by the agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Dependabot / package scanners** | Cover packages only, not the online services and platforms a project calls, and do not give the agent a sheet to check and close |
| **Vendor status pages and news** | Must be followed by a person, one vendor at a time, with no link to the project's own list |

---

## Use Cases

- **A coding agent keeps its project's outside tools under watch** and learns when one of them is breached.
- **Check a project after a supply-chain compromise** with `mario exposed`.
- **Check package versions without an account** through the public MCP endpoint.
