# Labeling Rules

These rules define how tickets are labeled in `data/tickets.jsonl` and how a prediction in `data/predictions.jsonl` is judged correct.

## 1. Categories

Every ticket is assigned exactly one category:

- `billing` — invoices, charges, payment methods, pricing questions.
- `technical` — bugs, outages, errors, broken features, integration issues.
- `refund` — requests for money back, disputed charges, cancellations that imply a refund.
- `account` — login, password, email changes, profile, access and permissions.
- `other` — anything that does not cleanly fit the above (feedback, general inquiry).

## 2. Urgency

Urgency reflects how much the user is blocked or how time-sensitive the issue is.

- `low` — informational, non-blocking, can wait days.
- `medium` — user is partially blocked or annoyed but has workarounds.
- `high` — user is fully blocked, money is visibly at risk, or a business deadline is at stake.

## 3. Routes

Each ticket is sent to exactly one destination:

- `billing_team` — billing and invoice questions without a refund ask.
- `tech_team` — technical failures, bugs, outages.
- `refund_team` — refund requests that fit standard policy.
- `account_team` — access, login, profile, and permission issues.
- `human_review` — anything ambiguous, mixed-intent, or policy-sensitive that a human should decide.

## 4. Edge case rules

- Mixed intent (e.g. billing issue + technical failure in the same ticket) goes to `human_review`.
- Angry or emotional tone does not automatically mean `high` urgency. Judge urgency by impact, not tone.
- Blocked access (cannot log in, locked out, cannot open the product) is usually `high` urgency.
- Policy-sensitive refund requests (outside standard window, partial use, unclear entitlement) go to `human_review` even if the category is `refund`.
- A ticket that mentions a business-critical deadline (launch, demo, client meeting) is at least `medium` and often `high`.
- Security-related reports (suspicious login, possible account compromise) are `account` + `high` and go to `account_team`.
- Pure feedback or feature requests with no blocker are `other` + `low` and go to `human_review`.
