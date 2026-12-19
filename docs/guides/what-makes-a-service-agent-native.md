---
layout: default
title: "What makes a service agent-native"
description: "The five admission tests this catalog applies, the narrow operator-surface exception, and the products that stay off the list."
permalink: /guides/what-makes-a-service-agent-native/
page_kind: document
ads: false
guide_order: 1
---

Most products that mention agents are describing a feature. A smaller set is describing the caller. The Agent-Native Index only lists the second kind, and it writes the distinction down so a new proposal can be refused for a reason instead of a mood. This guide is that distinction, taken from the repository's [contribution guide](https://github.com/haoruilee/awesome-agent-native-services/blob/main/CONTRIBUTING.md) and applied to the way the site is organized.

The practical problem is vocabulary. "AI-powered," "agent-ready," and "now with MCP" all show up on products that were built for a person at a screen. Some of those products are good. They are still the wrong entry in a catalog whose job is to help an agent, or the person wiring one, find infrastructure the agent can operate. The tests below are how this project says no.

## The five tests

A service on the standard track is evaluated against five criteria. Criteria 1–4 keep adapted human products and generic API wrappers out, while Criterion 5 pairs strong preference for per-agent identity with honest disclosure when current tools use account-scoped keys, OAuth clients, on-chain wallets, or local session attribution.

### The vendor has to mean agents

Official pages — the homepage, docs, repository README, `llms.txt`, `SKILL.md`, or MCP server metadata — have to name AI agents as a primary consumer. A footnote, an integration section, or a launch post is not positioning. Having a companion human web UI, dashboard, or studio does not fail this test as long as the agent interface (MCP, CLI, SDK, or HTTP API) is a first-class primary product surface. The contribution guide's pass examples leave little room: AgentMail's "Email for AI agents," Browserbase's "A web browser for AI agents & applications," HumanLayer's "Human in the Loop for AI Agents," Skyfire's "Identity and payments for autonomous AI agents." The fail examples are just as specific: a platform that is "now with AI agent support," a product for building apps and workflows and agents as one of several outputs, a developer platform that mentions agents in a post.

The quote has to be findable. Proposals paste the sentence and the URL. The dossier keeps the tagline in quotation marks so a later editor can see that the words were the vendor's. When the homepage changes, the update path is an issue with the new quote, not a silent rewrite. Positioning is easy to check and not sufficient on its own. A landing page can say "for agents" over a normal user API.

### The primitive has to be about an agent

The second test asks whether the service exposes at least one primitive or workflow shaped specifically for autonomous or coding agents. If it is simply a generic developer API that an agent happens to call, it belongs in general developer tooling rather than this list.

Pass examples from the guide are concrete. An inbox that belongs to the agent, with a webhook when mail arrives or a verification-code helper, is not a personal user inbox. An approval gate that puts the denial back into the agent's context is not a status field on a ticket. A Know Your Agent token, scoped wallet, or pre-action spend/signature safety check is not a human checkout page. A remote or local agent browser session with semantic snapshots, ref-based actions, or human takeover leases is not "we also have a headless mode." Cross-agent transcript indexing, agent-to-agent task handoff, quote-first / free-preview budget gates with success-only billing, and checkpoints between model calls are all agent-shaped primitives.

Fail examples are the ones people argue. A standard REST CRUD API any server could call. A generic scraping, weather, news, or RPC API whose only agent angle is a bolted-on MCP wrapper or x402 paywall with no agent-specific workflow primitive. An email API that still requires a human Gmail account. Those can be useful dependencies; they do not become agent-native just because an agent holds the key. The [communication collection](/categories/communication/) is built around this test: AgentMail's dossier describes inboxes created for the agent, threads as data, and inbound webhooks, which is why it is listed, while a general email API for applications is the comparison the contribution guide tells proposers to write down and then exclude.

### The agent has to be able to finish

The third test is whether the agent can complete the core loop this service provides without a person clicking through every step once connected.

That is not a demand that every action be unsupervised, nor that every tool run a heavyweight cloud control plane. Budgets, free previews or quote-before-pay gates, credit balances, local/project scope, session limits, and approval gates are how the test is met. Local zero-key stdio MCP servers, coding-agent plugins/hooks, OAuth 2.1 + PKCE flows, and stateless x402 wallet-paid endpoints all qualify. Skyfire's dossier describes operator-set spend limits on an agent wallet. HumanLayer's category is the approval itself, which only makes sense if the rest of the loop runs and then stops at a named step. The test looks for unattended execution of the happy path paired with honest constraints.

### The interface has to be for machines

On the standard track the primary interface is an MCP server (Streamable HTTP or stdio), SDK, HTTP/gRPC API, webhook, structured CLI, coding-agent plugin/hook, or machine-readable onboarding doc (`llms.txt` / `SKILL.md`). A management UI or studio can exist alongside it; it cannot be required for the agent's normal loop.

This is where a lot of "we added a chat panel" products fall over. The panel is the product. The API, if there is one, is an afterthought for the customer's developers. The catalog's service pages record the interfaces the dossier actually names, which is why one card says MCP and another does not. MCP is not the test. It is one way to pass the test. [Getting started with MCP servers](/guides/getting-started-with-mcp-servers/) treats the protocol as a tool surface, not as a synonym for agent-native.

The operator-surface track, below, is the deliberate exception. It exists so the rule does not pretend that a status line speaks HTTP.

### Identity, attribution, and honest boundaries

When a service acts in the world, dedicated per-agent identity, delegated permissions, and agent-attributed audit trails are strongly preferred — and expected for multi-agent custody or high-stakes messaging and payment platforms. [Payments for autonomous agents](/guides/payments-for-autonomous-agents/) is about wallets, mandates, and checks that exist because "the user clicked Buy" is no longer available.

At the same time, much of today's genuinely agent-native tooling runs locally with zero keys, settles statelessly per call from an agent's on-chain wallet (such as x402), or authorizes through an account-scoped API key or OAuth 2.1 client token. Those models are acceptable when Criteria 1–4 hold **and the dossier states the exact identity, permission, and audit boundary plainly** instead of pretending an account key is a per-agent credential. Read-only operator surfaces do not mint delegated authority either; they attach what they display to a concrete session and state clearly that observation is not authorization. The [oversight collection](/categories/oversight-and-approval/) is where refusal lives.

## The exception that is easy to stretch

A human-facing surface can qualify when it is purpose-built to operate live agents. The contribution guide sets five conditions, and they are conditions, not themes. The surface is for agents rather than for applications in general. It continuously interprets agent-specific state: a rollout or session, context pressure, tool or subagent activity, permissions, skills, MCP configuration, quota windows. It attributes that state to a concrete session. It is a dedicated operational surface, such as a CLI, a wrapper, a daemon, a hook, or a status-line protocol. And it documents the powers it does not have.

Claude HUD, listed in the [harness collection](/categories/agent-harnesses-and-control-planes/), is the shape of the operator track: a plugin whose job is to show what a coding agent is doing. The two Codex HUD entries are separate projects that both render a status line for Codex. They are not one product counted twice. Generic terminal themes and system monitors stay out even if someone skins them in the language of agents. The guide's phrase is that the exception changes the interface and delegation tests for read-only operator tools. It does not admit a product that was human first and later grew a tab.

Harnesses that own loop state sit next to those surfaces because both wrap an agent that can already act. LoopX's tagline in the catalog is a control plane for long-horizon agents. That is a different responsibility from a status line. The collection essay keeps the tracks apart so a reader does not install one and believe they bought the other.

## What the list refuses

The contribution guide names whole classes that are out no matter how the marketing is phrased.

Agent builders are for people who configure or visually assemble agents. The guide's examples include Dify, n8n, Flowise, AutoGen Studio, and LangGraph. RAG studios that help people build retrieval pipelines are out. The examples given are LlamaIndex Cloud and Cohere Compass. Chat workspaces where a person talks to a model are out. No-code bot platforms are out. None of that is a claim that those projects are low quality. It is a claim that a catalog of agent-native services becomes useless if it also contains the tools humans use to construct agents.

Agent-adapted services are the subtle bucket. The guide's examples are Resend after adding MCP, Stripe's Agent Toolkit, and Twilio: human products that grew an agent interface. They can be the right dependency for an application. They are recorded, when at all, as boundary cases in the repository README so the next proposer can see the refusal in advance. A thin MCP server on top of a human SaaS product does not relocate the product into this list. The primitive, the identity model, and the control plane still have to be about the agent.

## Signals that help, and do not admit

URL onboarding is the bonus the contribution guide weights highest. The agent reads one document and follows it. No SDK install, no dashboard, and no human-issued key as the join step itself. The repository keeps a current table. mails.dev, MailboxKit, and Moltbook are among the services marked that way. Shellmates used to be, and its join URL later returned HTTP 404, so the catalog keeps the entry and says the path is offline. A star means the join path is machine-readable. It is not a rank and not a security review.

MCP support, published Agent Skills, per-agent state, and machine-readable traces are recorded because they are evidence of the same design. They are medium-weight signals in the guide's table. A service with all of them can still fail positioning or identity. A service with none of them can still pass, if the five tests pass on an HTTP API alone. E2B's dossier, for example, centers on sandboxes for generated code. Whether a given release also ships an MCP server is a fact to check in the [E2B docs](https://e2b.dev/docs) and in the dossier, not a substitute for the sandbox primitive.

## How to read a page on this site

A collection essay says what that group is for. The cards under it are generated from the dossiers. A service introduction repeats the dossier's summary and the interfaces the catalog recorded. The file on GitHub is the evidence: the quote, the primitive, the protocol, and why a generic alternative was refused.

Apply the five tests before you trust a tagline. "Email for AI agents" fits AgentMail because the primitive is an inbox the agent creates. The same sentence on a product that only forwards a person's mailbox would fail the second test. After a service has passed, the guide for that job is about fit. Passing is not a recommendation.

## What this guide is not claiming

It is not a legal definition, and it is not a standard outside this repository. Other people use "agent-native" for a product philosophy about software that people mostly delegate to agents. Related idea, different scope. Here the phrase is an admission label with written tests.

The tests do not measure uptime, price, or how well a product works. A service can pass and still be a poor fit, early, or offline. The editorial policy is how those facts get corrected. If a test itself seems wrong, change the contribution guide in public, where the next proposal can see it. Quiet exceptions are how the list turns back into a pile of links.
