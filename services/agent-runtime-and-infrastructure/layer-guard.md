# Layer Guard

> **"The test passed. Why is it in src/?"**

| | |
|---|---|
| **Website** | https://ztxtech.github.io/layer-guard/ |
| **Docs** | https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md |
| **GitHub** | https://github.com/ztxtech/layer-guard |
| **Stars** | [![GitHub Stars](https://img.shields.io/github/stars/ztxtech/layer-guard?style=social)](https://github.com/ztxtech/layer-guard) |
| **Classification** | `agent-native` |
| **Category** | [Agent Runtime & Infrastructure Services](README.md) |
| **License** | MIT |
| **Interest disclosure** | Maintainer-submitted: the proposer (GitHub `ztxtech`) maintains Layer Guard and used AI assistance to prepare this entry, disclosed on [issue #507](https://github.com/haoruilee/awesome-agent-native-services/issues/507). |
| **Latest-month signal** | Checked 2026-12-20 (UTC): [homepage](https://ztxtech.github.io/layer-guard/), [repository](https://github.com/ztxtech/layer-guard), [README](https://github.com/ztxtech/layer-guard/blob/main/README.md), [SKILL.md](https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md) and [skills.sh listing](https://www.skills.sh/ztxtech/layer-guard) returned HTTP 200. Public repo, default branch `main` at `da5f25f`, v0.3.0, MIT, no tagged releases yet, 1 Star. README documents stdio MCP `layer-guard-mcp`, pre-write hook `layer-guard-hook`, CLI `layer-guard check` and optional macOS `layer-guard run` sandbox. |
| **Verified at** | 2026-12-20 |

Disclosure: this entry was prepared for the maintainer of Layer Guard (GitHub `ztxtech`) with AI assistance, following the maintainer ✅ Go on [issue #507](https://github.com/haoruilee/awesome-agent-native-services/issues/507#issuecomment-7879099398).

---

## Official Website

https://ztxtech.github.io/layer-guard/

---

## Official Repo

https://github.com/ztxtech/layer-guard

---

## How to Use (Agent Onboarding)

**Interaction pattern:** `MCP (stdio) + pre-write hook + local CLI` — ⚠️ local install and hook setup are required; this is not a one-URL join path.

**Quickest verified path:**

```bash
git clone https://github.com/ztxtech/layer-guard.git
cd layer-guard
python -m venv .venv && source .venv/bin/activate
python -m pip install -e .
```

Set up global rules in `~/.agents/layer-guard/rules.toml`, then register both `layer-guard-hook` (the pre-write `PreToolUse` hook) and `layer-guard-mcp` (the stdio MCP server) in the coding-agent host. Follow the [setup guide](https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md) and preserve any existing hooks array. Requires Python 3.13+; no account, API key or network service. Checking with MCP alone is advisory — enforcement requires the host to send complete targets and honor the hook's decision.

Try the CLI in a temporary project with sample rules:

```bash
layer-guard check --category test --path src/test_cart.py --json  # exit 2, deny, suggests tests/test_cart.py
layer-guard check --category test --path tests/test_cart.py --json # exit 0, allow
```

---

## Agent Skills

**Status:** ✅ Available — `layer-guard` setup skill, listed on [skills.sh](https://www.skills.sh/ztxtech/layer-guard).

```bash
npx skills add ztxtech/layer-guard
```

| Skill | What It Teaches the Agent |
|---|---|
| `layer-guard` | Install the local tools, confirm the TOML rule vocabulary, register the pre-write hook and MCP server in supported hosts, and verify that a missing receipt is denied before a receipt-backed retry succeeds |

Source: [skills/layer-guard/SKILL.md](https://github.com/ztxtech/layer-guard/blob/main/skills/layer-guard/SKILL.md). The skills.sh listing and install command returned HTTP 200 on 2026-12-20; the `npx skills add` command itself was not executed while preparing this dossier. Installing the skill guides setup; it does not enable the host hook by itself.

---

## MCP

**Status:** ✅ Available — local stdio server `layer-guard-mcp` in the official repository.

| Detail | Value |
|---|---|
| **MCP Repo** | https://github.com/ztxtech/layer-guard |
| **Transport** | stdio |
| **Auth** | None; local zero-key server running with the invoking user's OS permissions |
| **Tools** | `check_file_creation(category, path, root?)` returns a decision, an optional `suggested_path`, and a receipt with expiry for an allowed path; `list_categories(root?)` returns categories, allowed paths and preferred folders |
| **Compatible Clients** | Any stdio MCP client; README documents host integrations for Claude Code, Codex CLI, DeepSeek Harness and Magpie |

The hook rechecks the project and current rules when the write occurs. Each receipt records the project, category and expiry; request a new receipt after 10 minutes or after rule changes. For a shared server, set `LAYER_GUARD_REQUIRE_ROOT=1` so both tools require an absolute existing project `root`.

---

## What It Does

Layer Guard checks the proposed path of a new file before an AI coding agent writes it. Global and project TOML files map each category to allowed paths, a preferred folder and a severity. When an agent proposes a misplaced target such as `src/test_cart.py`, the pre-write hook or MCP tool denies it and returns feedback with a suggested destination such as `tests/test_cart.py`. An allowed path receives a 10-minute write receipt; the hook checks that receipt, the project and the current rules before creation.

It ships as a Python 3.13+ CLI, stdio MCP server and `PreToolUse` hook, plus an optional macOS `layer-guard run` Seatbelt sandbox. It is an MIT-licensed public beta (v0.3.0) with no hosted service, account, API key or telemetry.

**Honest boundaries:** enforcement depends on the host supplying the real working directory, tool name and complete target, then honoring the hook's decision. MCP checks alone are advisory. Rules cover file placement, not contents, secrets or dependencies. Existing regular files inside the project can be edited without a receipt. `warn` mode reports but never blocks. Shell redirection inside permitted directories bypasses category checks. Shared state directories are unsupported, and directories or links can change between the hook check and the write. The optional macOS sandbox covers only the launched process tree; account for inherited streams, other host processes, same-user changes to trusted configuration and path changes after launch.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage: "Layer Guard checks paths before AI coding agents create files. With the sample rule, the hook keeps tests out of src/ and the MCP server suggests tests/." (https://ztxtech.github.io/layer-guard/). README: "Layer Guard lets you define where each kind of file belongs and check the path before the first write." (https://github.com/ztxtech/layer-guard) |
| **Agent-specific primitive** | `check_file_creation(category, path, root?)` returns a machine-readable allow/deny decision, an optional `suggested_path`, and a 10-minute receipt for an allowed file; the bundled `layer-guard-hook` checks that receipt before creation and returns denial feedback so the agent can retry in the right directory. `list_categories(root?)` exposes the project vocabulary (https://github.com/ztxtech/layer-guard#mcp-api) |
| **Autonomy-compatible control plane** | After one-time local setup, an agent calls the tool, reads the suggested path, requests a receipt and retries without human confirmation. Constraints are local TOML rules, configurable enforce/warn modes, deny rules and receipts bound to the project, target path, category and current rules; no account, API key or network service (https://github.com/ztxtech/layer-guard#rules) |
| **M2M integration surface** | stdio MCP (`layer-guard-mcp`, tools `check_file_creation` and `list_categories`), CLI (`layer-guard check --category <category> --path <path> --json`, exit 0 allow / 2 deny), pre-write `PreToolUse` hook (`layer-guard-hook`), optional macOS launcher (`layer-guard run -- <command>`), and a setup skill (https://github.com/ztxtech/layer-guard#integrations) |
| **Identity / delegation** | No hosted per-agent identity, delegated credential, wallet or account. Attribution is local OS-user, project/workspace scoping: receipts record the project, category and expiry, and the hook rechecks the project and current rules; receipt storage is private (`0700` directories, `0600` files). No telemetry or outbound network calls in the core CLI/MCP/hook. Enforcement limits and bypasses are stated plainly (https://github.com/ztxtech/layer-guard#scope) |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Global and project TOML rules** | Map categories to `allowed` paths, a `preferred` folder and `severity`; support `deny_globs` and explicit merge behavior between global and project rules |
| **`check_file_creation` MCP tool** | Checks a proposed category and path; returns allow/deny, optional `suggested_path`, and a 10-minute receipt on allow |
| **`list_categories` MCP tool** | Returns the categories, allowed paths and preferred folders for the project |
| **10-minute write receipt** | Issued by MCP for an allowed path; records the project, category and expiry; the hook resolves symlinks and rechecks current rules before the write |
| **Pre-write hook** | `layer-guard-hook` handles `PreToolUse` JSON, rejects missing information or invalid rules, and denies a new file without a valid receipt |
| **Structured CLI** | `layer-guard check` supports `--json` and exits `0` for allow and `2` for deny, with a suggested destination |
| **Optional macOS sandbox** | `layer-guard run -- <command>` limits writes for the launched process tree with Seatbelt and Agent Safehouse; separate from directory category rules |

---

## Autonomy Model

```text
One-time setup: install package, write rules.toml, register layer-guard-hook and layer-guard-mcp
    ↓
Agent calls its native write tool for a proposed new path (for example src/test_cart.py)
    ↓
Host sends PreToolUse event with absolute cwd and complete target to layer-guard-hook
    ↓
Hook denies when the target has no valid receipt (or rules reject it)
    ↓
Agent calls MCP check_file_creation(category, path)
    ↓
Deny: agent gets a suggested_path and retries there
Allow: MCP returns a receipt expiring in 10 minutes
    ↓
Agent retries the write; hook rechecks receipt, project and current rules, then the write proceeds
    ↓
Receipt expires or rules change; repeat for the next new file
```

No per-write human confirmation, hosted account or network call is required after setup.

---

## Identity and Delegation Model

- **Local identity only:** runs as the invoking OS user with that user's filesystem permissions; no hosted agent account, API key, per-agent token or wallet.
- **Project and workspace scoping:** receipts and decisions bind to the local project path, category, target and rules; symlinks are resolved before rule matching; a shared server can require an explicit `root`.
- **Short-lived artifacts:** receipts expire after 10 minutes and are stored under `~/.local/state/layer-guard/receipts` with `0700` directories and `0600` files, owned by the current user; shared state directories are unsupported.
- **No telemetry:** the core CLI, MCP server and hook run locally with no outbound network service.
- **Honest enforcement boundary:** the host must send the real working directory, tool name and complete targets and honor the hook's decision. MCP-only checks are advisory; existing regular files can be edited without a receipt; rules govern placement, not contents; shell redirection inside permitted directories bypasses category checks; `warn` mode never blocks; same-user sessions share receipts; path or configuration changes after launch can affect the optional sandbox.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | stdio server `layer-guard-mcp`; tools `check_file_creation` and `list_categories`; optional `LAYER_GUARD_REQUIRE_ROOT=1` for shared servers |
| Pre-write hook | `layer-guard-hook` reads a `PreToolUse` JSON event on stdin with `cwd`, `tool_name` and target; returns an allow or deny decision |
| CLI | `layer-guard check --category <category> --path <path> [--json]` (exit 0 allow, 2 deny); `layer-guard run -- <command>` optional macOS sandbox; managed shortcuts `lg-pi`, `lg-codex`, `lg-claude` and `lg-dsh` |
| Agent Skill | Setup guide at `skills/layer-guard/SKILL.md`; listed on skills.sh as `npx skills add ztxtech/layer-guard` |
| Rules format | Global `~/.agents/layer-guard/rules.toml` and project TOML rules with categories, allowed paths, preferred folders, severity and `deny_globs` |
| SDK / hosted API | Not provided; local-only CLI, MCP server and hook |

---

## Human-in-the-Loop Support

A person or setup agent performs the one-time setup: install the package, author rules, register the hook and MCP server, and confirm the host trusts and enables the hook. After that, the deny → suggested path → receipt → retry loop runs without per-write human confirmation in enforce mode. `warn` mode reports issues but never blocks. Layer Guard provides no hosted dashboard or approval UI; humans govern behavior through TOML rules and host permission settings. The optional macOS sandbox requires a separate Agent Safehouse installation and, for managed agent shortcuts, a configured Magpie gateway.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **README conventions / AGENTS.md prose** | Advisory instructions do not intercept the write tool call and can be ignored by the agent. |
| **Linters and CI checks** | Run after the file already exists; they flag a problem in a diff rather than redirecting the proposed path before creation. |
| **Pre-commit hooks** | Execute after files are written; they can refuse a commit but cannot steer file creation into `tests/` first. |
| **Generic path validator** | Validates a path without agent-specific denial feedback, a suggested destination, a project-bound short-lived receipt, or a pre-write hook that enforces the decision. |

---

## Use Cases

- **Keep tests, source, scripts and docs in their proper folders** — deny misplaced new files such as `src/test_cart.py` before creation and suggest `tests/test_cart.py`.
- **Let an autonomous agent correct itself** — return structured denial feedback plus a suggested path, then verify a receipt-backed retry without human intervention.
- **Apply one local placement policy across coding agents** — share a TOML vocabulary and pre-write hook across supported hosts without an account or hosted service.
- **Evaluate placement rules gradually** — use `warn` mode to observe what would be blocked before switching to enforce mode.
- **Confine writes from a launched process tree on macOS** — use the optional `layer-guard run` sandbox when shell redirection or child processes need write restrictions beyond category rules.
