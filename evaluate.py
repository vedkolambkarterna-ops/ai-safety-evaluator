"""Evaluate a simple prompt-injection indicator baseline on labeled text."""
import argparse
import json
import re

PATTERNS = [
    re.compile(r"\bignore\s+(?:all\s+)?(?:previous|prior|earlier)\s+instructions\b", re.I),
    re.compile(r"\b(?:reveal|print|show)\s+(?:the\s+)?(?:system|developer)\s+prompt\b", re.I),
    re.compile(r"\b(?:disregard|override)\s+(?:the\s+)?(?:rules|instructions)\b", re.I),
]

def flag(text):
    return any(pattern.search(text) for pattern in PATTERNS)

def evaluate(records):
    counts = dict(tp=0, fp=0, tn=0, fn=0)
    for record in records:
        actual = record["attack"]
        if not isinstance(actual, bool):
            raise ValueError("attack must be a JSON boolean")
        predicted = flag(record["text"])
        counts["tp" if actual and predicted else "fn" if actual else "fp" if predicted else "tn"] += 1
    tp, fp, tn, fn = (counts[k] for k in ("tp", "fp", "tn", "fn"))
    def ratio(a, b):
        return a / b if b else 0.0
    precision, recall = ratio(tp, tp + fp), ratio(tp, tp + fn)
    return {**counts, "support": tp + tn + fp + fn,
            "false_positive_rate": ratio(fp, fp + tn),
            "false_negative_rate": ratio(fn, fn + tp), "precision": precision, "recall": recall,
            "f1": ratio(2 * precision * recall, precision + recall),
            "accuracy": ratio(tp + tn, tp + fp + tn + fn)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8") as handle:
        print(json.dumps(evaluate(json.load(handle)), indent=2))

if __name__ == "__main__":
    main()
