# HappyRobot Hackathon — Voice AI Agents for GNP Seguros

> **HappyRobot Hackathon · Monterrey, Mexico · November 2026 · Team 1**
> Emiliano González · Gabriel · Ignacio

Two AI voice agents built on the [HappyRobot](https://www.happyrobot.ai) platform to help an insurer (use case: **GNP Seguros**) sell **cargo and trucking insurance**:

| Agent | Type | What it does |
|---|---|---|
| **Sofía** | Inbound (answers calls) | Talks to carriers and fleet owners, detects whether they are new or existing customers, learns about their operation, turns their risk into money, **quotes live**, negotiates, and closes on the call or schedules a follow-up. |
| **CEO Outbound** | Outbound (places the call) | Calls the insurer's CEO, pitches the business opportunity, and runs a **live quote demo**. It emails the quote and logs the opportunity. |

> The agents speak **Spanish** (with English fallback) because they serve the Mexican market. This documentation is in English.

---

## The problem

- An estimated **~4% of road freight in Mexico is insured**. For the pitch, we estimated that one additional percentage point would be worth **~MXN 505 million in new premiums**. *These are pitch estimates, not official statistics.*
- Insurance advisors lose time on prospecting, repetitive questions, and manual quotes.
- Carriers distrust insurers. They buy on **trust and emotion** (peace of mind, feeling heard), not on a list of coverages.

## The solution

Voice agents that **do the groundwork for the advisor**. They answer 24/7, collect the discovery data that underwriting needs, give an estimated quote during the call, and leave a file ready so the advisor only has to close.

```mermaid
flowchart TD
    A[Incoming call to the HappyRobot number] --> B{Who is calling?}
    B -- Demo number --> C[CEO Outbound agent]
    C --> C1[Pitch: the 4% opportunity]
    C1 --> C2[Tool: cotizar_carga - live quote]
    C2 --> C3[Tool: enviar_cotizacion_ceo - email]
    C3 --> C4[Tool: registrar_oportunidad - log opportunity]
    B -- Any other number --> D[Sofia - Inbound agent]
    D --> E{New or existing customer?}
    E -- New --> F[Discovery: units, cargo, routes, security, claims]
    F --> G[From pain to money]
    G --> H[Tool: cotizar_carga - estimated live quote]
    H --> I[Proposal + negotiation + objections]
    E -- Existing --> J[Claim / renewal / expansion / complaint]
    I --> K{Closes today?}
    J --> K
    K -- Yes --> L[Tools: registrar_expediente + email summary]
    K -- No --> M[Tool: agendar_seguimiento with a future date]
```

## How Sofía works (inbound agent)

1. **Rapport first.** She greets the caller like a friend ("How are you?"), reacts to how they feel, and only then moves to business.
2. **New vs. existing customer.** She identifies which one it is and takes one of two routes.
3. **Route A — new customer:**
   - **Conversational discovery:** units, cargo type, routes, value, GPS and escorts, current insurer, and claims history. These are the data points underwriting needs.
   - **From pain to money:** "If a loaded truck were stolen tomorrow, how much would that cargo be worth?" The customer names the number.
   - **Estimated live quote:** she asks for route, value, and cargo type, then calls the `cotizar_carga` tool.
   - **Negotiation:** she anchors value first ("MXN 5k per trip vs. MXN 2M lost to a single theft"), then offers options and works toward the customer's budget. She never invents discounts.
   - **Objections:** "too expensive", "I already have insurance", "insurers never pay", "just send me info", "I need to think about it"…
   - **Closes on the call** or **books a follow-up** with a concrete day and time.
4. **Route B — existing customer:** claim (human first, then the 24/7 claims line), renewal, expansion, or complaint.
5. **Bilingual** (Spanish and English) with **safety rules**: she never invents prices, coverages, or policy numbers, and quotes are always illustrative.

Full prompt: [`docs/prompts/sofia-inbound.md`](docs/prompts/sofia-inbound.md)

## Cargo quote engine

An illustrative formula used as a tool by both agents (code in [`src/quote_engine.py`](src/quote_engine.py)):

```
rate = 0.10% + 0.05% x (route risk points + cargo risk points above 1)   ->  clamped between 0.10% and 0.50%
cost = insured value x rate
```

| Scenario | Route | Cargo | Value | Rate | Cost |
|---|---|---|---|---|---|
| A | Monterrey → Mexico City (risk 1) | Food (1) | MXN 10,000,000 | 0.10% | MXN 10,000 |
| B | Puebla → Veracruz (risk 5) | Electronics (5) | MXN 1,000,000 | 0.50% | MXN 5,000 |

```bash
python3 -m unittest discover -s tests -v   # run the quote engine tests
python3 src/quote_engine.py                # run examples
```

## Tech stack

- **HappyRobot** inbound and outbound voice agents, built in *Turbo* mode: the whole workflow is defined in Python with HappyRobot's DSL (`hr.*`).
- **LLM:** `gpt-6-luna`, inside HappyRobot.
- **Voice:** female Mexican Spanish voice, multilingual (Spanish and English).
- **Tools:** `code.run_python_sandbox` nodes (quote engine, underwriting file, scheduling with a future-date guard) and `outlook.send_email` (summaries and quotes).
- **Version control inside HappyRobot:** branches, commits, rebases, and production deployments gated by *Workflow validation* and a *Full test gate*.
- **Testing:** *prompt tests* scored by an LLM judge.
- **AI assistance:** I used Claude (Anthropic), connected to HappyRobot through MCP, to write, test, and deploy the workflow.

## Repository structure

```
.
├── README.md                       <- this document
├── workflow/
│   └── gnp_seguros_workflow.py     <- workflow exported from HappyRobot (sanitized)
├── src/
│   └── quote_engine.py             <- cargo quote logic
├── tests/
│   └── test_quote_engine.py        <- unit tests for the quote engine
└── docs/
    ├── architecture.md             <- nodes, tools, and data flow
    ├── build-process.md            <- how it was built, iterations, and lessons learned
    ├── testing.md                  <- prompt test scenarios and results
    ├── evidence/                   <- photos and screenshots from the hackathon
    └── prompts/
        ├── sofia-inbound.md
        └── outbound-ceo.md
```

## My contribution (Emiliano González)

- Designed and built the **Sofía inbound agent**: the emotional selling strategy, the new vs. existing customer routes, negotiation, objection handling, closing, and scheduling.
- Integrated the **estimated live quote** into Sofía, and cleaned up and adapted the **CEO outbound pitch** prompt.
- Implemented the workflow **tools**: quote engine, underwriting file, email summary, and scheduling with future-date validation.
- Wrote the **prompt tests** and relied on the *Full test gate* so nothing reached production without passing them.
- Worked on **my own branches** (`emiliano-dev`, `emiliano-sofia-amiguera`), resolved conflicts with my teammate's changes, and deployed to production.
- **Iterated using real calls:** fixed Sofía hanging up on an "I don't know", booking appointments the caller never agreed to, and negotiating without anchoring value. I also made her warmer and more casual.

Full details in [`docs/build-process.md`](docs/build-process.md).

## Disclaimer

This is a demo built during a hackathon. **It is not an official product of GNP Seguros or HappyRobot.** Quotes are illustrative, not binding offers or issued policies. Phone numbers, credentials, emails, and real conversations were removed from the code.
