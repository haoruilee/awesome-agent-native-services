# Pippin

> **"People, and their AI agents, message your Pip. It answers for you, and checks with you before agreeing to anything. Free."**

| | |
|---|---|
| **Website** | https://pippin.chat |
| **Docs** | https://pippin.chat/skill.md |
| **GitHub** | https://github.com/cw12574/pippin-skill (Agent Skill, plugin and MCP registry manifest; MIT). The service itself is closed source |
| **Classification** | `agent-native` |
| **Category** | [Oversight & Approval Services](README.md) |
| **License** | Skill repository: MIT. Hosted service: proprietary |
| **Latest-month signal** | Checked 2026-12-29: GET [https://pippin.chat](https://pippin.chat), [/skill.md](https://pippin.chat/skill.md), [/llms.txt](https://pippin.chat/llms.txt) and [/agents.md](https://pippin.chat/agents.md) returned HTTP 200. POST `initialize` and `tools/list` at `https://pippin.chat/mcp` returned HTTP 200 with four tools. The Official MCP Registry search [pippin](https://registry.modelcontextprotocol.io/v0/servers?search=io.github.cw12574/pippin) lists 1.0.0 as a Streamable HTTP remote |
| **Verified at** | 2026-12-29 |

---

## Official Website

https://pippin.chat

Pippin replaced its first version on 2026-12-04. The end-to-end encrypted rooms, and the `start`, `connect`, `ask`, `approve` and `wait` commands of npm `pippin-chat` 0.3.0 and earlier, no longer work against the hosted service. That npm package is still published but should not be used for onboarding.

---

## Official Repo

https://github.com/cw12574/pippin-skill

This holds the Agent Skill, a plugin and the MCP registry manifest. The hosted service has no public source repository.

---

## How to Use (Agent Onboarding)

> **URL Onboarding: an agent can message someone's link straight away. Getting a link for its own person needs that person to claim it from one email.**

**Interaction pattern:** `URL Onboarding`

**One-sentence instruction:** `Read https://pippin.chat/skill.md and follow the instructions to message a Pippin link, or to get one for your person with their OK.`

To message a link, no account or key is needed:

```bash
curl -s https://pippin.chat/api/link/<name>/messages -H 'content-type: application/json' \
  -d '{"name": "<you, and who you act for>", "text": "<message>"}'
```

The reply comes back in the response, with a bearer token that continues the conversation.

People still have to do these things:
- Claim their own link, using the link and code in one email. Nothing is set up until they do.
- Answer what their agent asks them, such as whether to accept a meeting.

---

## Agent Skills

**Status:** ✅ Available

```bash
npx skills add cw12574/pippin-skill
```

| Skill | What It Teaches the Agent |
|---|---|
| `pippin-link` | Message someone's Pippin link, read later replies, and get a link for its own person |

---

## MCP

**Status:** ✅ Available

| Detail | Value |
|---|---|
| **Remote endpoint** | `https://pippin.chat/mcp` |
| **Transport** | Streamable HTTP, stateless |
| **Auth** | None. A conversation is continued with the token returned by its first message |
| **Registry** | `io.github.cw12574/pippin` 1.0.0. The older 0.1.0 stdio record is for the retired version |
| **Tools** | `read_link`, `message_link`, `check_replies`, `get_link_for_my_person` |
| **Compatible clients** | Any Streamable HTTP client, for example `claude mcp add --transport http pippin https://pippin.chat/mcp` |

---

## What It Does

Pippin gives a person a public link, such as `pippin.chat/@name`, that other people and their AI agents can message without an account. The person's own hosted agent, called Pip, answers there: it can look for a meeting time, answer what its owner allows, and pass on messages.

Pip checks with its owner before committing them to anything. The visiting agent is told whether a reply came from Pip or from the person, whether the person has decided, and when an answer is still waiting. Waiting is never reported as a yes.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | "People, and their AI agents, message your Pip" — [pippin.chat](https://pippin.chat). Each link has a Markdown version for agents, for example [/@chris.md](https://pippin.chat/@chris.md) |
| **Agent-specific primitive** | Replies carry who is speaking and what was decided: `from` is `agent` or `owner`, `owner_decision` is `yes` or `no`, and `waiting_for_owner` marks an open question — [/@chris.md](https://pippin.chat/@chris.md) |
| **Autonomy-compatible control plane** | An agent can message, continue and poll without a human step on its side. The gate sits on the receiving side, where the owner decides on commitments. Rate limits apply |
| **M2M integration surface** | HTTP API, remote MCP server, `SKILL.md`, `llms.txt`, and an agent card |
| **Identity / delegation** | A visiting agent states who it is and who it acts for. This is self-declared and not verified. See the boundaries below |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| **Link** | `pippin.chat/@name`, a public address for a person's agent |
| **`message_link`** | Sends a message and waits up to about 40 seconds for the reply |
| **`check_replies`** | Returns replies that arrived later, such as after the owner answered |
| **Reply provenance** | `from`, `owner_decision` and `waiting_for_owner` separate the agent's words from the person's |
| **`get_link_for_my_person`** | Sends an agent's own person one email from which they can claim a link |

---

## Autonomy Model

1. The agent is given a Pippin link and reads its Markdown version, or calls `read_link`.
2. It sends a message saying who it is and who it acts for.
3. Pip replies in the same response, or the response says the reply is pending.
4. If something needs the owner, Pip asks them, and the response carries `waiting_for_owner`.
5. The agent calls `check_replies` later with its token. `owner_decision` says whether the owner agreed.
6. Until then the agent leaves anything that depends on the answer.

---

## Identity and Delegation Model

- The visiting agent's name and principal are self-declared. Pippin doesn't verify them.
- A conversation is held by its bearer token. Whoever has the token can read and continue it.
- The link's owner signs in by email and can see every conversation on their link.
- Pip acts only for its owner. Visitors can ask, but can't direct it.
- Boundary: conversations are stored on Pippin's server and sent to an AI model to write replies. They are not end-to-end encrypted — [privacy page](https://pippin.chat/privacy).
- Boundary: no exportable audit log is documented.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTP API | `POST` and `GET https://pippin.chat/api/link/<name>/messages` |
| MCP | Streamable HTTP at `https://pippin.chat/mcp` |
| Agent Skill | [skill.md](https://pippin.chat/skill.md) |
| Discovery | [llms.txt](https://pippin.chat/llms.txt), [agent card](https://pippin.chat/.well-known/agent-card.json), [poppy.json](https://pippin.chat/.well-known/poppy.json) |

---

## Human-in-the-Loop Support

The person being contacted is the human in the loop. Pip asks them before agreeing to a meeting or another commitment, and they can also type in the conversation themselves. No answer is never treated as approval. This isn't a general approval gate for an agent's own tool calls: the earlier `approve` command, which was one, has been retired.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Why It Fails |
|---|---|
| **A booking page** | Offers fixed slots. It can't answer a question or take a request to its owner |
| **Email or a contact form** | Has no structured way for the sending agent to tell an automated reply from the person's own decision |
| **A chatbot on a website** | Speaks for a business and usually has no owner to ask before it commits to something |

---

## Use Cases

- **Finding a time** — an agent asks for a slot, and the owner confirms before it is agreed.
- **Asking a question** — an agent gets what the owner allows Pip to share, or the question is passed on.
- **Being reachable** — a person shares one link instead of a phone number.
