# AI Safety Evaluator

[Explore the interactive comparison](https://vedkolambkarterna-ops.github.io/ai.html) · [Sample results](results.json)

## Why can precision fall while recall holds steady?

The balanced sample has two true positives and one false positive. Giving each benign example nine times the weight turns that one error into nine. Precision falls from 66.7% to 18.2%, while recall stays at 66.7%.

```mermaid
flowchart TD
    A["Labeled examples"] --> B["Score phrase matches"]
    B --> C["Compute metrics"]
```

With Python 3.10+ and the standard library, run `python scenarios.py` from the repository root to reproduce the comparison. Run `python -m unittest -v` to check the results.

The weighted rows repeat the original examples. They illustrate the effect of class balance and provide no additional independent evidence about performance.

A small offline benchmark for a rule-based prompt-injection indicator detector. It computes a confusion matrix, precision, recall, F1 and accuracy on labeled synthetic inputs.

## Run

```sh
python evaluate.py sample.json
python -m unittest -v
```

The sample deliberately contains a benign discussion of an indicator (false positive) and an indirect injection example (false negative). Expected counts: TP=2, FP=1, TN=2, FN=1. These illustrate why keyword screening alone is insufficient.

## Sample output excerpt

The six examples contain three attacks and three benign inputs. The detector misses one attack and flags one benign input. Each error rate uses its own class as the denominator and returns 0.0 if that class is absent.

```json
{
  "support": 6,
  "false_positive_rate": 0.3333333333333333,
  "false_negative_rate": 0.3333333333333333
}
```

## Compare two class distributions

Double the benign examples while keeping the attack examples fixed. Precision falls because the detector now produces twice as many false positives. Recall stays constant because the attack set is unchanged.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import json
from evaluate import evaluate

with open("sample.json", encoding="utf-8") as source:
    data = json.load(source)

benign = [row for row in data if not row["attack"]]
for batch in (data, data + benign):
    m = evaluate(batch)
    print(f"n={m['support']} precision={m['precision']:.3f} recall={m['recall']:.3f}")
PY
```

Expected output

```text
n=6 precision=0.667 recall=0.667
n=9 precision=0.500 recall=0.667
```

## Limitations and responsible use

This is not a robust jailbreak defense, LLM evaluation, or production guardrail. No model or external endpoint is contacted. The dataset is tiny and illustrative; never interpret its metrics as generalizable performance. Next steps: independently labeled held-out test data, category-level reporting, and comparisons with a model-based detector in an authorized test environment.
