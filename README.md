# AI Safety Evaluator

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

## Limitations and responsible use

This is not a robust jailbreak defense, LLM evaluation, or production guardrail. No model or external endpoint is contacted. The dataset is tiny and illustrative; never interpret its metrics as generalizable performance. Next steps: independently labeled held-out test data, category-level reporting, and comparisons with a model-based detector in an authorized test environment.
