"""Standalone evaluation script for RV-Bench.

Usage:
    python -m evaluation.evaluate \
        --predictions ./results/predictions.json \
        --labels ./data/math_rv.json \
        --output_dir ./results

    # With original questions for OOR metric
    python -m evaluation.evaluate \
        --predictions ./results/rv_predictions.json \
        --labels ./data/math_rv.json \
        --sp_predictions ./results/sp_predictions.json \
        --sp_labels ./data/math_sp.json \
        --output_dir ./results
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from evaluation.metrics import compute_all_metrics


def load_json(path: str) -> list:
    """Load a JSON file containing a list of question-answer dicts."""
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    raise ValueError(f"Expected a JSON list in {path}, got {type(data).__name__}")


def main():
    parser = argparse.ArgumentParser(description="Evaluate model predictions on RV-Bench.")
    parser.add_argument("--predictions", type=str, required=True,
                        help="Path to RV predictions JSON file.")
    parser.add_argument("--labels", type=str, required=True,
                        help="Path to RV labels JSON file.")
    parser.add_argument("--sp_predictions", type=str, default=None,
                        help="Path to original (SP) predictions JSON file (for OOR metric).")
    parser.add_argument("--sp_labels", type=str, default=None,
                        help="Path to original (SP) labels JSON file (for OOR metric).")
    parser.add_argument("--num_per_group", type=int, default=5,
                        help="Number of questions per group (default: 5).")
    parser.add_argument("--output_dir", type=str, default="./results",
                        help="Directory to save evaluation results.")
    args = parser.parse_args()

    # Load data
    rv_predictions = load_json(args.predictions)
    rv_labels = load_json(args.labels)

    sp_predictions = load_json(args.sp_predictions) if args.sp_predictions else None
    sp_labels = load_json(args.sp_labels) if args.sp_labels else None

    print(f"Loaded {len(rv_predictions)} RV predictions, {len(rv_labels)} RV labels.")
    if sp_predictions:
        print(f"Loaded {len(sp_predictions)} SP predictions, {len(sp_labels)} SP labels.")

    # Compute metrics
    results = compute_all_metrics(
        rv_predictions=rv_predictions,
        rv_labels=rv_labels,
        sp_predictions=sp_predictions,
        sp_labels=sp_labels,
        n=args.num_per_group,
    )

    # Display results
    print("\n" + "=" * 50)
    print("RV-Bench Evaluation Results")
    print("=" * 50)
    for metric, value in results.items():
        if value is not None:
            print(f"  {metric:>8s}: {value:.4f} ({value * 100:.2f}%)")
        else:
            print(f"  {metric:>8s}: N/A (provide SP data for this metric)")
    print("=" * 50)

    # Save results
    os.makedirs(args.output_dir, exist_ok=True)
    output_path = os.path.join(args.output_dir, "eval_results.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"\nResults saved to {output_path}")


if __name__ == "__main__":
    main()
