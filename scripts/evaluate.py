"""Compare triage predictions against expected labels and print accuracy."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TICKETS_PATH = ROOT / "data" / "tickets.jsonl"
PREDICTIONS_PATH = ROOT / "data" / "predictions.jsonl"

FIELDS = ("category", "urgency", "route")


def load_jsonl(path):
    records = {}
    with path.open() as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            records[obj["id"]] = obj
    return records


def main():
    tickets = load_jsonl(TICKETS_PATH)
    predictions = load_jsonl(PREDICTIONS_PATH)

    if not predictions:
        print("No predictions found. Fill data/predictions.jsonl first.")
        return

    evaluated = 0
    correct = {f: 0 for f in FIELDS}
    full_match = 0
    missing_from_predictions = []
    missing_from_tickets = []

    for tid, ticket in tickets.items():
        pred = predictions.get(tid)
        if pred is None:
            missing_from_predictions.append(tid)
            continue
        evaluated += 1
        all_match = True
        for field in FIELDS:
            expected = ticket.get(f"expected_{field}")
            actual = pred.get(field)
            if expected == actual:
                correct[field] += 1
            else:
                all_match = False
        if all_match:
            full_match += 1

    for pid in predictions:
        if pid not in tickets:
            missing_from_tickets.append(pid)

    print(f"Tickets: {len(tickets)}")
    print(f"Predictions: {len(predictions)}")
    print(f"Evaluated: {evaluated}")
    if evaluated:
        for field in FIELDS:
            pct = 100 * correct[field] / evaluated
            print(f"  {field:<9} {correct[field]}/{evaluated} ({pct:.1f}%)")
        pct = 100 * full_match / evaluated
        print(f"  full      {full_match}/{evaluated} ({pct:.1f}%)")
    if missing_from_predictions:
        print(f"Missing predictions for: {', '.join(missing_from_predictions)}")
    if missing_from_tickets:
        print(f"Predictions without a ticket: {', '.join(missing_from_tickets)}")


if __name__ == "__main__":
    main()
