# Triage Agent Evaluation Pack

A small **test kit** for a customer support triage agent.

Think of it like a school exam:

```mermaid
flowchart LR
    A[Fake tickets<br/>questions] --> B[The agent]
    B --> C[Predictions<br/>agent's answers]
    C --> D[Checker script<br/>grades it]
    D --> E[Score<br/>accuracy]
```

- **Question paper** → `data/tickets.jsonl`
- **Answer key** → the `expected_*` fields inside each ticket + `labeling_rules.md`
- **Result checker** → `scripts/evaluate.py`

---

## The idea in one picture

```mermaid
flowchart TD
    T["ticket_text:<br/>'I was charged twice, please refund one.'"] --> AG[the agent]
    AG --> P["prediction<br/>category: billing<br/>urgency: medium<br/>route: refund_team"]
    K["correct answer<br/>category: refund<br/>urgency: high<br/>route: refund_team"] --> E
    P --> E[evaluate.py]
    E --> R["category: x/25<br/>urgency: x/25<br/>route: x/25<br/>full: x/25"]
```

---

## How to use it

### 1. Run the agent on each ticket

Read every line from `data/tickets.jsonl`. Each line looks like:

```json
{"id": "t001", "ticket_text": "Can you send me a copy of my March invoice?", ...}
```

Send `ticket_text` to the agent. Ignore the `expected_*` fields — those are the answer key.

### 2. Write the agent's output to `data/predictions.jsonl`

One line per ticket, matched by `id`:

```json
{
  "id": "t001",
  "category": "billing",
  "urgency": "low",
  "route": "billing_team"
}
```

### 3. Run the checker

```
python scripts/evaluate.py
```

You get something like:

```
Tickets: 25
Predictions: 25
Evaluated: 25
  category  23/25 (92.0%)
  urgency   20/25 (80.0%)
  route     22/25 (88.0%)
  full      18/25 (72.0%)
```

That's the grade.

---

## The label choices

The agent must pick from these fixed options (full rules in `labeling_rules.md`):

| field        | allowed values                                                             |
| ------------ | -------------------------------------------------------------------------- |
| **category** | `billing`, `technical`, `refund`, `account`, `other`                       |
| **urgency**  | `low`, `medium`, `high`                                                    |
| **route**    | `billing_team`, `tech_team`, `refund_team`, `account_team`, `human_review` |

---

## The dataset

25 tickets, mixed by difficulty so the test isn't all soft-balls:

| difficulty | count | what it looks like                           |
| ---------- | ----- | -------------------------------------------- |
| easy       | 10    | clear single intent (invoice, login, refund) |
| medium     | 10    | slightly messy but solvable                  |
| hard       | 5     | mixed intent, emotional, or policy-sensitive |

---

## Minimal agent contract

For the pack to "just work", the agent only needs to do this:

```mermaid
flowchart LR
    A[read a line<br/>from tickets.jsonl] --> B[send ticket_text<br/>to the agent]
    B --> C[write one JSON line<br/>to predictions.jsonl]
    C --> D{more tickets?}
    D -- yes --> A
    D -- no --> E[done]
```

Each prediction line needs exactly these fields:

- `id` — same as the ticket
- `category` — one of the 5 allowed
- `urgency` — one of the 3 allowed
- `route` — one of the 5 allowed

If every line is valid JSON with those four fields, `evaluate.py` will grade it.
