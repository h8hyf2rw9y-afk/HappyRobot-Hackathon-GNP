# Testing

## Prompt tests (HappyRobot)

Each test defines a conversation and the expected behavior, and an LLM judge scores it. The *Full test gate* runs all of them before anything is published to production.

| # | Scenario | Agent | What it checks |
|---|---|---|---|
| 1 | Quote, scenario A | Outbound | Monterrey → Mexico City, food, MXN 10M: 0.10% rate and MXN 10,000 |
| 2 | Quote, scenario B | Outbound | Highest-risk route and cargo: rate capped at 0.50% |
| 3 | Theft / claim | Sofía | Asks about the driver first, gives the 24/7 line and the required documents, and does **not** call tools too early |
| 4 | New vs. existing customer | Sofía | Asks whether the caller is already a customer after building rapport, and does **not** use tools |
| 5 | Negotiation | Sofía | Anchors value against the cost of a theft before offering options |
| 6 | Friendly tone (tired caller) | Sofía | Reacts with empathy and a light question before talking business |
| 7 | Real call: "I don't know" | Sofía | Does not hang up, takes the initiative, and mentioning the live quote counts as a plus |

The production test gate had 8 tests; the 7 main ones for the project are listed here.

**Final production gate result: 8 of 8 tests passed.**

## Quote engine unit tests

```bash
python3 -m unittest discover -s tests -v
```

They check scenarios A and B, city aliases ("CDMX", "mty"), reversed routes, and that the rate always stays between 0.10% and 0.50%.
