# traceroot

> **"the open-source platform that continuously improves your ai agents."**

| | |
|---|---|
| **Website** | https://traceroot.ai |
| **Docs** | https://traceroot.ai/docs |
| **GitHub** | https://github.com/traceroot-ai/traceroot |
| **Classification** | `agent-native` |
| **Category** | [Observability & Tracing Services](README.md) |
| **License** | Apache 2.0 core; the `ee/` folders are under a separate Enterprise license |
| **Verified at** | 2026-12-16 |
| **URL onboarding** | ⚠️ Requires human setup: a person signs in once in the browser or creates a project API key. |
| **Disclosure** | [Proposed by a traceroot employee](https://github.com/haoruilee/awesome-agent-native-services/issues/468). |

---

## Official Website

https://traceroot.ai

---

## Official Repo

https://github.com/traceroot-ai/traceroot

Agent Skills: https://github.com/traceroot-ai/traceroot-skills. CLI: https://github.com/traceroot-ai/traceroot-cli.

---

## How to Use (Agent Onboarding)

**Interaction pattern:** CLI setup run by a coding agent, remote MCP, or SDK with a project API key

⚠️ A person signs in once in the browser, or creates a project API key. After that a coding agent can follow https://traceroot.ai/docs/getting-started/coding-agents.md to add tracing to a repository and read the results.

```
# Add tracing to a repository (Python or TypeScript):
npx -y traceroot-cli@latest setup --no-input --api-key "$TRACEROOT_API_KEY"

# Remote MCP (Streamable HTTP, OAuth sign-in or API key):
claude mcp add --transport http traceroot https://mcp.traceroot.ai/mcp

# Coding-time Skills:
npx skills add traceroot-ai/traceroot-skills

# SDK:
pip install traceroot   # or: npm install @traceroot-ai/traceroot
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add traceroot-ai/traceroot-skills
```

| Skill | What It Teaches the Agent |
|---|---|
| `traceroot-quickstart` | Send a first trace and confirm that the SDK and API key work |
| `traceroot-instrument-repo` | Add tracing to an existing Python or TypeScript codebase |
| `traceroot-cli` | Read recorded traces, signals, datasets and evaluation runs from the terminal |
| `traceroot-eval` | Write and run offline evaluations with datasets, scorers and LLM judges |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | https://mcp.traceroot.ai/mcp |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth sign-in with a project picker, or a project API key as a bearer token |
| **Scope** | Read-only for project data; each connection reads one project |
| **Tools** | 25 tools covering traces, sessions, detector results, alerts, dashboards, datasets, evaluation runs, read-only SQL and sending feedback |
| **Compatible Clients** | Claude, Claude Code, ChatGPT, Cursor and Gemini CLI ([setup](https://traceroot.ai/docs/mcp/get-started)) |

---

## What It Does

traceroot records each agent run as a trace: the model calls, tool calls and agent steps, with inputs, outputs, token usage, cost and timing. The Python and TypeScript SDKs are built on OpenTelemetry.

Detectors use an LLM judge to check a sample of production traces for one problem each, such as a hallucination, a failed task or a logic error. Repeated hits for the same problem are grouped into one signal, which reopens by itself if the problem comes back after it was resolved. The traceroot Agent reads a trace from the signal and, when GitHub is connected, the code at the commit that ran, then writes a root cause analysis.

A coding agent can read all of this over the CLI, the API or MCP, change the agent's code, and run an offline evaluation against a versioned dataset before shipping.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage headline: "the open-source platform that continuously improves your ai agents." https://traceroot.ai |
| **Agent-specific primitive** | Agent run traces, [detectors](https://traceroot.ai/docs/detectors/introduction) that judge each sampled run, and [signals](https://traceroot.ai/docs/signals/introduction) that follow one recurring problem across many runs. None of these has a use without an agent run to judge. |
| **Autonomy-compatible control plane** | Tracing is passive and detectors run on their own, so nobody has to act during an agent run. With a project API key, a coding agent reads traces and evaluation runs without a click. Constraints: project API keys are read-only for detectors and signals, MCP is read-only for project data, and fix pull requests are optional and reviewed by a person. |
| **M2M integration surface** | Python and TypeScript SDKs, [CLI](https://traceroot.ai/docs/cli/get-started) with JSON output, [public REST API](https://traceroot.ai/docs/api-reference/authentication), remote [MCP server](https://traceroot.ai/docs/mcp/get-started) |
| **Identity / delegation** | Every span belongs to one trace, and traces can be grouped into a session, so a result is attributed to a specific run. Access is delegated per project through OAuth or an API key. traceroot does not issue a separate identity to each agent and does not enforce what an agent may do. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Trace** | One agent run as a span tree, with inputs, outputs, token usage, cost and timing |
| **Session** | Traces that belong to the same conversation or task |
| **Detector** | An LLM judge that checks traces for one problem, with a filter and a sampling rate |
| **Signal** | One recurring problem across many traces, with a status, a root cause analysis and automatic reopening |
| **Dataset** | Versioned cases used for evaluation |
| **Evaluation run** | A candidate version of an agent scored on a dataset by code scorers or LLM judges |

---

## Autonomy Model

1. A coding agent runs `traceroot-cli setup` and adds the SDK to the repository.
2. The instrumented agent runs as usual, and each run arrives as a trace.
3. About a minute after a trace ends, the matching detectors judge it at their sampling rate.
4. Hits for the same problem are grouped into a signal, and root cause analysis runs automatically or on request.
5. The coding agent reads the signal, the trace and the analysis, and proposes a change.
6. It runs an offline evaluation on a dataset to compare the new version with the last one.
7. If the problem returns after the signal was resolved, the signal reopens.

---

## Identity and Delegation Model

- A project API key belongs to one project and cannot create or change resources such as detectors and signals.
- An MCP connection made by OAuth reads the one project that the person picked, and can be disconnected at any time in account settings.
- A signal's status is changed by a signed-in user with the member role or higher, and the change is recorded with that user's name and reason.
- traceroot does not give each agent its own credential. Runs are told apart by trace, session and project.
- Observation is not enforcement: traceroot does not approve or block an agent's actions.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| Python SDK | `pip install traceroot` |
| TypeScript SDK | `npm install @traceroot-ai/traceroot` |
| CLI | `npx -y traceroot-cli@latest` |
| REST API | `/api/v1/public` on traceroot Cloud or a self-hosted deployment ([authentication](https://traceroot.ai/docs/api-reference/authentication)) |
| MCP | `https://mcp.traceroot.ai/mcp` (Streamable HTTP) |
| Docs for agents | https://traceroot.ai/llms.txt, https://traceroot.ai/docs/getting-started/coding-agents.md |

Self-hosting is documented at https://traceroot.ai/docs/developer/self-hosting.

---

## Human-in-the-Loop Support

A person does the first sign-in or creates the API key, reviews signals and changes their status. Fix pull requests are optional, and a person reviews and merges them. traceroot has no approval gate for actions inside a running agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Application performance monitoring** | Reports slow requests and returned errors. An agent run can finish without an error and still do the wrong thing, and these tools do not judge the run or group repeated agent failures. |
| **Log search** | Stores lines of text. It has no agent run tree, no judge, and no dataset to check a new version against. |

---

## Use Cases

- **Catch silent failures** — flag production runs that finished without an error but missed the task.
- **Follow a recurring problem** — keep repeated failures in one signal and learn when a fix did not hold.
- **Give a coding agent the evidence** — let it read the failing trace and the analysis over the CLI or MCP before it edits code.
- **Compare versions before shipping** — run the same dataset against two versions of an agent.
