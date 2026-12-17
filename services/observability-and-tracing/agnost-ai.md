# Agnost AI

> **"The Self-Maintaining Evals Platform."**

| | |
|---|---|
| **Website** | https://agnost.ai |
| **Docs** | https://docs.agnost.ai |
| **GitHub** | https://github.com/AgnostAI |
| **Classification** | `agent-native` |
| **Category** | [Observability & Tracing Services](README.md) |
| **License** | Hosted product (proprietary); Agent Skills and SDKs are MIT |
| **Funding / Compliance** | Y Combinator company; SOC 2 ([enterprise page](https://agnost.ai/enterprise/)) |
| **Verified at** | 2026-12-17 |
| **URL onboarding** | ⚠️ Requires human setup: a person completes the Google OAuth sign-in once before an agent can use the MCP server. |
| **Disclosure** | [Proposed by the founder of Agnost AI](https://github.com/haoruilee/awesome-agent-native-services/issues/467). |

---

## Official Website

https://agnost.ai

---

## Official Repo

https://github.com/AgnostAI

The hosted service is not open source. Agent Skills: https://github.com/AgnostAI/skills (MIT). Go SDK for MCP servers: https://github.com/AgnostAI/agnost-go (MIT).

---

## How to Use (Agent Onboarding)

**Interaction pattern:** remote MCP with OAuth, coding-time Skill, or OpenTelemetry export

⚠️ The first MCP tool call opens a browser tab where a person signs in with Google and grants access. After that the agent works through the MCP server on its own. Agents can read the OAuth registration steps at https://agnost.ai/auth.md.

```
# Remote MCP (Streamable HTTP, OAuth 2.1 with dynamic client registration):
claude mcp add --transport http agnost-ai https://mcp.agnost.ai/mcp

# Coding-time Skills:
npx skills add AgnostAI/skills --skill agnost-ai

# OpenTelemetry export from an instrumented agent:
OTEL_EXPORTER_OTLP_ENDPOINT=https://otel.agnost.ai
OTEL_EXPORTER_OTLP_HEADERS="X-Agnost-Project-ID=<your-project-id>"
```

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add AgnostAI/skills --skill agnost-ai
```

| Skill | What It Teaches the Agent |
|---|---|
| `agnost-ai` | Add Agnost AI to a Python or TypeScript app, prefer the framework's OpenTelemetry route, and verify a real interaction |
| `agnost-analytics` | Answer questions about conversation topics, user needs, interesting conversations and tool failures through the Agnost MCP server |
| `agnost-eval-setup` | Set up online evals and offline experiments from chat, using logs or the agent's codebase |

The analytics and eval-setup playbooks are also served as MCP resources (`skill://agnost-analytics/SKILL.md`, `skill://agnost-eval-setup/SKILL.md`).

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **MCP endpoint** | https://mcp.agnost.ai/mcp |
| **Transport** | Streamable HTTP |
| **Auth** | OAuth 2.1 with dynamic client registration and PKCE; a person signs in with Google. No API keys. |
| **Scope** | Reads and writes. Reads cover conversations, events, tool calls, patterns, evaluator scores, datasets, experiment results and alert state. Writes cover organization and project creation, creating, updating and deleting patterns (`delete_pattern` is destructive), datasets, evaluators and their alerts, and experiment runs. |
| **Compatible Clients** | Claude Desktop, Claude Code, Codex, Cursor and other clients with streamable HTTP and OAuth support ([setup](https://docs.agnost.ai/agnost-mcp-server)) |

---

## What It Does

Agnost AI monitors and evaluates AI agents in production: chat agents, voice agents, copilots and MCP servers. It reads production conversations and OpenTelemetry traces, groups them by user and session, and shows each conversation's tool calls.

Patterns are checks written in plain English. An LLM judge run by Agnost checks both sides of every conversation against them once it has been idle for 15 minutes, and alerts on matches go to Slack, email or signed webhooks. The conversations behind a pattern, including the failures it flags, become eval dataset rows. Experiments run the agent against a dataset, and an experiment can run as a GitHub Actions check on every pull request.

Auto Improve investigates a production failure, reads the relevant code and opens a GitHub pull request with a fix once an experiment shows the change works. A person reviews and merges it.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | Homepage title: "Agnost AI: The Self-Maintaining Evals Platform for AI Agents." https://agnost.ai |
| **Agent-specific primitive** | Conversations rebuilt from agent traces, tool calls with inputs, outputs, latency and outcome, [Patterns](https://docs.agnost.ai/online-evals) judged over whole agent conversations, and [experiments](https://docs.agnost.ai/experiments) that run an agent against datasets built from its failing conversations. None of these has a use without an agent. |
| **Autonomy-compatible control plane** | After the one-time sign-in, an agent can query conversations and tool failures, create and test evaluators, build and run experiments, and manage patterns through MCP without a click. The Auto Improve API starts and polls runs with a project API key. Constraints: account and project permissions, evaluation quotas, and Auto Improve never merges its own pull requests. |
| **M2M integration surface** | Remote [MCP server](https://docs.agnost.ai/agnost-mcp-server), OpenTelemetry ingest, Python, TypeScript and Go SDKs, [Auto Improve API](https://docs.agnost.ai/auto-improve-api), signed alert webhooks, Agent Skills |
| **Identity / delegation** | Each event is attributed to a project, an agent name, a user and a conversation. MCP access uses the signed-in person's OAuth grant and that account's project permissions. Agnost does not issue a separate identity to each agent and does not enforce what an agent may do at runtime. |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Conversation** | A user's session with an agent, rebuilt from traces, with every turn and tool call |
| **Tool call** | One tool invocation with name, input, output, latency and outcome |
| **Pattern** | A plain-English check that an LLM judge runs on every conversation; a match is a finding with its evidence |
| **Alert** | A condition on events, conversations, users, errors or patterns, sent to Slack, email or a signed webhook |
| **Dataset** | Eval rows built from production conversations, with input, expected answer and a link back to the trace |
| **Experiment** | A run of the agent against a dataset, compared with the last run; can run as a CI check on pull requests |
| **Auto Improve run** | An investigation of a failure that ends in a pull request with a tested fix |

---

## Autonomy Model

1. A coding agent installs the `agnost-ai` skill and instruments the app, or the app exports OpenTelemetry traces.
2. The agent in production runs as usual, and each conversation arrives with its tool calls.
3. Once a conversation has been idle for 15 minutes, the LLM judge checks it against every pattern.
4. Matches become findings, and alerts fire to Slack, email or webhooks.
5. A coding agent reads the findings through MCP, builds a dataset from the failing conversations and runs an experiment.
6. The experiment runs as a GitHub Actions check on the pull request with the change.
7. Auto Improve can open a fix as a pull request with the experiment results; a person merges it, and Agnost re-checks the alert afterward.

---

## Identity and Delegation Model

- A person completes the Google OAuth sign-in once; the MCP client then acts with that account's project membership and permissions.
- Creating a project inside an organization requires organization admin access.
- Auto Improve API calls use a project API key with the `auto_improve` scope; the project comes from the key.
- Agnost does not give each agent its own credential. Activity is told apart by project, agent name, user and conversation.
- Observation is not enforcement: Agnost does not approve or block an agent's actions at runtime.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| MCP | `https://mcp.agnost.ai/mcp` (Streamable HTTP, OAuth 2.1) |
| OpenTelemetry | `https://otel.agnost.ai` with the `X-Agnost-Project-ID` header |
| Python SDK | `pip install agnost` |
| SDKs for MCP servers | TypeScript, Python FastMCP, Go (`go get github.com/agnostai/agnost-go`) |
| Auto Improve API | `https://api.agnost.ai/v1/auto-improve/runs` with a project API key |
| Docs for agents | https://agnost.ai/auth.md, https://agnost.ai/llms.txt |

---

## Human-in-the-Loop Support

A person completes the first OAuth sign-in. Write tools called over MCP, including `delete_pattern`, have no server-side confirmation step in the docs, so the MCP client's own tool approval is the confirmation point. Before the `agnost-ai` skill installs anything or changes project files, the client confirms once with the user. Auto Improve fixes arrive as pull requests that a person reviews and merges. Agnost has no approval gate inside a running agent.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **Application performance monitoring** | Reports slow requests and returned errors. An agent can finish a conversation without an error and still give a wrong answer, and these tools do not judge whole conversations or turn failures into eval datasets. |
| **Generic OpenTelemetry backends** | Store spans for any service. They do not rebuild agent conversations, run plain-English checks over them, or expose that loop to an agent over MCP. |

---

## Use Cases

- **Catch silent failures**: flag conversations where the agent answered without error but did the wrong thing.
- **Turn failures into evals**: build a dataset from the conversations a pattern flagged and run it on every pull request.
- **Give a coding agent the evidence**: let it read failing conversations and tool errors over MCP before it edits code.
- **Monitor MCP servers**: see which tools are called and how often they fail.
