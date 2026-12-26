"""Measure the effect of class balance without inventing independent samples."""
import json
from pathlib import Path
from evaluate import evaluate


def scenarios():
    data = json.loads(Path(__file__).with_name("sample.json").read_text(encoding="utf-8"))
    return {label: evaluate([row for row in data
                             for _ in range(1 if row["attack"] else copies)])
            for label, copies in [("Balanced", 1), ("3× benign", 3), ("9× benign", 9)]}


if __name__ == "__main__":
    print(json.dumps(scenarios(), indent=2))
