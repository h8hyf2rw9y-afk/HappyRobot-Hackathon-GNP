# How it was built

## 1. Setup

- I connected Claude to HappyRobot through **MCP (Model Context Protocol)**. That let me read, edit, test, and deploy the workflow from a single conversation.
- I chose **Turbo** mode: the whole workflow is written as Python code with HappyRobot's DSL, instead of dragging nodes around.
- To avoid affecting my teammates, I created **my own branch** (`emiliano-dev`) and kept pulling in the team's new commits.

## 2. Defining the business

- **Target customer:** advisors at an insurer that sells trucking insurance (GNP Seguros), with carriers and fleet owners as end users.
- **Two audiences:** the **CEO**, with a business-opportunity pitch and a demo, and the **advisors**, for whom Sofía does the prospecting groundwork.
- **Sales principle:** people buy on emotion and trust, and numbers only confirm the decision. That is why Sofía translates the customer's pain into money using the customer's own figures.
- **Research:** I studied the industry's typical objections ("too expensive", "I already have an agent", "insurers never pay"…) and GNP's **trucks, tractors, and trailers** product.

## 3. Building in stages

1. **Sofía's base prompt:** who she is, what she sells, and how she talks.
2. **New vs. existing customers:** existing customers skip the prospect-style questioning.
3. **Tools:** quote engine, underwriting file, email summary, and scheduling.
4. **Estimated live quote** inside Sofía's call, with the same logic as the CEO demo.
5. **Outbound agent:** I cleaned up and adapted the CEO pitch prompt the team had drafted.
6. **Prompt tests** for the critical scenarios.

## 4. Teamwork

- Gabriel was working on the same branch as me. We agreed to **commit every change** so each of us could see the other's work.
- When **conflicts** came up (simultaneous edits, Gabriel's uncommitted changes), I first saved his changes in a commit. Then I compared commits and, when needed, created a clean branch (`emiliano-sofia-amiguera`) from his latest commit so none of his work was lost.
- At the end I **rebased** my branch onto the deployed version so the team stayed in sync.

## 5. Iterating with real calls

I called the agent and reviewed the transcripts. Every problem became a fix and a new test:

| Problem found | Fix |
|---|---|
| Sofía **hung up** when a prospect said "I don't know why I called" | "You lead the sale" section: an "I don't know" is not a no, and Sofía takes the initiative with a hook and the live quote |
| She **booked appointments** nobody asked for, with wrong dates | A "critical tool rule" at the top of the prompt and a **future-date guard** in code |
| She **did not anchor value** when negotiating | Rule: in the first reply to a price objection, always compare the cost of insurance with the loss from a single theft |
| Tone was **too formal** and answers too long | A "warm and friendly" style: casual "tú", asks "how are you?", shows empathy, one or two sentences per turn |
| She used tools during a **claim** call | Human first and the 24/7 claims line, and tools only after collecting the basic data |

## 6. Deployment

- Every version went through **Workflow validation** and the **Full test gate**, which runs all prompt tests.
- One deployment failed the gate (6 of 8 tests). I closed it, fixed the prompt and the test expectations, and redeployed with **8 of 8 tests passing**.

## Lessons learned

- **Critical rules belong in code, not only in the prompt.** The future-date guard stopped an error that the prompt alone could not.
- **Testing with real calls** surfaces problems that no written test anticipates.
- **One branch per person and frequent commits** prevent lost work when several people edit the same workflow.
- **A voice agent sounds natural** when it uses short sentences, asks one question at a time, and reacts to what the person said.
