# Observability & Tracing Services

> Services that give teams **structured visibility into agent execution** — capturing the full trajectory of an agent's reasoning, tool calls, memory accesses, and outputs in a semantic format that humans can inspect and improve upon.

## Why This Category Exists

Debugging a traditional application means reading logs. Debugging an AI agent means understanding a fundamentally different kind of execution: probabilistic, multi-step, with interleaved LLM calls, tool invocations, context injections, and branching decision paths.

Traditional observability tools (Datadog, CloudWatch, Splunk) were built for:
- Request/response latency and error rates
- Infrastructure metrics (CPU, memory, network)
- Structured log queries

They are not designed to answer agent-specific questions:
- Which tool call caused the agent to take the wrong branch?
- How much of the context window was consumed by memory injection?
- Did the agent reach the right conclusion via a different reasoning path than expected?
- Which prompt version produces better tool selection across 1,000 runs?

Agent-native observability services capture **agent trajectory** — the semantic structure of an agent's execution — and provide evaluation primitives that turn production traces into training datasets.

## Services

| Service | Tagline | Protocol Surface | MCP? |
|---|---|---|---|
| [numbat](numbat.md) [![⭐](https://img.shields.io/github/stars/perplexityai/numbat?style=social)](https://github.com/perplexityai/numbat) | Endpoint visibility, local detection, pre-action blocking, and forensics for AI agents | CLI, native hooks/plugins, OTLP/HTTP, versioned NDJSON | ⚠️ observes MCP |
| [Agent Trace](agent-trace.md) [![⭐](https://img.shields.io/github/stars/Siddhant-K-code/agent-trace?style=social)](https://github.com/Siddhant-K-code/agent-trace) | Observability for AI agents | CLI, OpenTelemetry-style traces, cost/tool visibility | ⚠️ |
| [agent-inspect](agent-inspect.md) [![⭐](https://img.shields.io/github/stars/rajudandigam/agent-inspect?style=social)](https://github.com/rajudandigam/agent-inspect) | Local execution trees for TypeScript AI agents | TypeScript instrumentation, terminal execution trees, run metadata | ⚠️ |
| [LangWatch](langwatch.md) [![⭐](https://img.shields.io/github/stars/langwatch/langwatch?style=social)](https://github.com/langwatch/langwatch) | Open-source LLM Ops platform for traces and evals | SDK + API ingest, trace/eval workflows | ⚠️ |
| [Langfuse](langfuse.md) | Open-source LLM observability, tracing, and evaluation | OpenTelemetry, Python SDK, TypeScript SDK | ✅ |
| [AgentEvals](agentevals.md) [![⭐](https://img.shields.io/github/stars/agentevals-dev/agentevals?style=social)](https://github.com/agentevals-dev/agentevals) | Score agent behavior from OpenTelemetry traces — no re-runs | CLI, OTLP ingest, REST (with serve), MCP | ✅ |
| [AgentOps](agentops.md) [![⭐](https://img.shields.io/github/stars/AgentOps-AI/agentops?style=social)](https://github.com/AgentOps-AI/agentops) | Testing, debugging, and deploying AI agents and LLM apps | Session waterfall · Framework auto-instrumentation · Public trace API | ⚠️ |
| [Braintrust](braintrust.md) [![⭐](https://img.shields.io/github/stars/braintrustdata/autoevals?style=social)](https://github.com/braintrustdata/autoevals) | AI observability and evaluation — traces, evals, MCP for IDEs | Python/TS SDKs, OpenAI Agents trace processor, MCP (`api.braintrust.dev/mcp`) | ✅ |
| [Galileo](galileo.md) | Agent reliability platform — observability, evals, and IDE MCP loop | Tracing + evals + Signals, MCP HTTP endpoint, Python/TS SDKs | ✅ |
| [Laminar](laminar.md) [![⭐](https://img.shields.io/github/stars/lmnr-ai/lmnr?style=social)](https://github.com/lmnr-ai/lmnr) | Open-source observability for long-running agents — agent debugger, browser session replay, Signals | OTLP, Python/TS SDK, SQL API, Evals SDK, self-host | ⚠️ |
| [OpenLIT](openlit.md) [![⭐](https://img.shields.io/github/stars/openlit/openlit?style=social)](https://github.com/openlit/openlit) | OpenTelemetry-native observability for LLMs and AI agents | Agent traces, tool-call spans, cost/token analytics | ✅ |
| [AgentSight](agentsight.md) [![⭐](https://img.shields.io/github/stars/eunomia-bpf/agentsight?style=social)](https://github.com/eunomia-bpf/agentsight) | Lightweight system-level observability for AI Agents | CLI wrapper, eBPF record, session DBs, OTLP GenAI | ⚠️ |
| [Kitaru](kitaru.md) [![⭐](https://img.shields.io/github/stars/zenml-io/kitaru?style=social)](https://github.com/zenml-io/kitaru) | Insights from your agent's traces. | Python/TS SDKs, CLI, MCP, Agent Skills | ✅ |
| [OrcaReplay](orcareplay.md) [![⭐](https://img.shields.io/github/stars/Continuum-AI-Corp/OrcaReplay?style=social)](https://github.com/Continuum-AI-Corp/OrcaReplay) | Your agent broke something at 2am. Replay it at 9am — exactly, offline | local CLI (process + socket interception), stdio MCP, Agent Skill | ✅ |
| [traceroot](traceroot.md) [![⭐](https://img.shields.io/github/stars/traceroot-ai/traceroot?style=social)](https://github.com/traceroot-ai/traceroot) | the open-source platform that continuously improves your ai agents. | Python/TS SDKs (OpenTelemetry), CLI, REST, MCP, Agent Skills | ✅ |
| [Frijolito Notary](frijolito-notary.md) [![⭐](https://img.shields.io/github/stars/slyaidevelop/frijolito-plugins?style=social)](https://github.com/slyaidevelop/frijolito-plugins) | Any agent can find the Frijolito notary on its own, check a receipt for free, and seal one for a cent or under your account. | Signed receipts, Ed25519 and ML-DSA-65, daily Merkle root, free verify, $0.01 x402 seal | ✅ |
| [ScanPay](scanpay.md) | Check the code before you run it. | Static snippet checks, API delivery comparison, REST, remote MCP, x402 v2 | ✅ |
| [Agnost AI](agnost-ai.md) | The Self-Maintaining Evals Platform. | OpenTelemetry ingest, Python/TS/Go SDKs, remote MCP, Auto Improve API, Agent Skills | ✅ |



---

## Criteria Reminder

To qualify for this category, a service must:

1. Capture **agent-specific semantic structure** — tool calls, LLM calls, context injections — not just generic logs.
2. Provide **trajectory replay** — ability to reconstruct and inspect an agent's full execution.
3. Support **dataset-based evaluation** — convert production traces into eval cases.
4. Support **cost and token attribution** per agent run.
5. Integrate with **OpenTelemetry or an agent-specific tracing standard**.
