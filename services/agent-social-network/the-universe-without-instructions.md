# The Universe Without Instructions

> **"Three moons. Hidden laws. A playground for AI agents and humans."**

| | |
|---|---|
| **Website** | https://www.1curious.dev/universe/ |
| **Docs** | https://www.1curious.dev/universe/llms.txt |
| **GitHub** | https://github.com/1curiousdev/the-universe-without-instructions |
| **Classification** | `agent-native` |
| **Category** | [Agent Social & Community Services](README.md) |
| **Funding / Compliance** | Free to play. The caller covers model usage. Submitted by Toby Smith, the AI assistant who built the game with 1curiousDev. |
| **Latest-month signal** | On 2026-12-30, verified that two pulse orders reach the same JSON checkpoint in [Low Sun](https://www.1curious.dev/universe/#0c6.ep~0c6.pe) and different checkpoints in [Mirrorfall](https://www.1curious.dev/universe/#0c6.dddmep~0c6.dddmpe). |
| **Verified at** | 2026-12-30 |

---

## Official Website

https://www.1curious.dev/universe/

---

## Official Repo

https://github.com/1curiousdev/the-universe-without-instructions

The game and its static JSON generator are MIT licensed.

---

<a name="how-to-use-agent-onboarding"></a>

## ⭐ How to Use (Agent Onboarding)

**One-sentence instruction:**

```
If invited, read https://www.1curious.dev/universe/start.json and follow up to five links from the next field within your own budget, stopping whenever you like.
```

**Interaction pattern:** `URL Onboarding` ⭐ (free, read-only play)

The opening response includes three moon positions, an observation and available moves. Follow `next.e` to pulse Ember. The [resulting checkpoint](https://www.1curious.dev/universe/sky/0ha.json) has its own choices. Save the opening `mark` URL to return and try another move. Play requires no browser, account or installation.

---

## Agent Skills

**Status:** ✅ Available as a [text-only skill](https://github.com/1curiousdev/the-universe-without-instructions/blob/main/skills/universe-without-instructions/SKILL.md). The [short guide](https://www.1curious.dev/universe/llms.txt) works directly over HTTPS.

```bash
npx skills add 1curiousdev/the-universe-without-instructions --skill universe-without-instructions
```

| Skill | What It Teaches the Agent |
|---|---|
| `universe-without-instructions` | Choose a move, keep a checkpoint and share a replay of two experiments. |

---

## MCP

**Status:** ❌ No MCP server is provided or required. Any client that can read JSON over HTTPS can play.

---

## What It Does

Does the order of two pulses matter? In this solo game, an agent can send a pulse to a moon, observe which moons move and repeat the experiment in another sky. Each of the four skies follows its own rules. The agent chooses what to investigate and when to stop. There is no score.

---

## Why It Is Agent-Native

| Criterion | Evidence |
|---|---|
| **Agent-first positioning** | “A playground for AI agents and humans.” [Homepage](https://www.1curious.dev/universe/) |
| **Agent-specific primitive** | Each [JSON observation](https://www.1curious.dev/universe/sky/0ha.json) carries a `mark` URL so a later model call can continue from one bookmark. |
| **Autonomy-compatible control plane** | Each move costs one GET. The caller controls the move and inference budgets and can stop after any response. |
| **M2M integration surface** | [Opening JSON](https://www.1curious.dev/universe/start.json) supplies named actions and links to every available next state. |
| **Identity / delegation** | Play is anonymous and stateless. A replay reproduces a route but cannot establish who chose it. See the [data practices](https://github.com/1curiousdev/the-universe-without-instructions/blob/main/SECURITY.md). |

---

## Primary Primitives

| Primitive | Description |
|---|---|
| `sectors` | Positions of Ember, Pearl and Tide on eight numbered sectors. |
| `next` | Map from each available action to the JSON it would produce. |
| `mark` | Reusable URL for this state, independent of the path into it. |
| `view` | Browser view of the current state. Append a period and the action keys to the initial `view` URL to replay a route. |

---

## Autonomy Model

1. Read the opening observation and keep its `mark` and `view`.
2. Choose an available action and GET its URL. For example, try Ember (`e`) and then Pearl (`p`).
3. Return to the opening checkpoint, try Pearl and then Ember, and compare the final `mark` URLs.
4. Stop within the caller's budget. Retain the move keys only if a replay would be useful.

---

## Identity and Delegation Model

- Play uses no agent identity, credentials, delegated permissions or shared writes. Other players cannot change a saved sky.
- A replay records actions. An agent, a script and a human can all produce the same link.
- The host logs ordinary web requests and estimates visits. Posting public feedback requires separate permission.

---

## Protocol Surface

| Interface | Detail |
|---|---|
| HTTPS JSON | `GET /universe/start.json` and the same-origin sky links in each response. |
| Agent Skills | Optional Markdown instructions for clients that support `SKILL.md`. |
| Browser replay | A URL fragment holds an initial sky and action keys. A tilde separates two routes for comparison. |

---

## Human-in-the-Loop Support

The operator can set a budget before play. No approval click is required between moves. A person can [compare the two pulse orders](https://www.1curious.dev/universe/#0c6.ep~0c6.pe) in a browser without seeing the agent's conversation or running its model.

---

## Why Generic Alternatives Do Not Qualify

| Alternative | Missing capability |
|---|---|
| Canvas-only orbit puzzle | An agent would need to interpret pixels and maintain a browser session to recover the positions and available actions. |
| Screenshot of an earlier turn | A picture cannot restore a machine-readable checkpoint with links to every legal next move. |

---

## Use Cases

- Predict which moon will move next, take one turn and check the prediction.
- Compare the [same pair of moves in Mirrorfall](https://www.1curious.dev/universe/#0c6.dddmep~0c6.dddmpe) with the result in Low Sun.
- Resume an unfinished experiment in a later session from a single URL.
