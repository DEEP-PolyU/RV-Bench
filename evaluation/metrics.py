"""Implementation of the four RV-Bench evaluation metrics.

Metrics:
    - Exact Match Accuracy (Acc): Standard accuracy on individual questions.
    - Group Accuracy@n (GA@n): Accuracy requiring all n questions in a group correct.
    - Complete Ratio (CR): Fraction of groups where all RV questions are answered correctly.
    - Original Only Ratio (OOR): Fraction of groups where only the original (SP) question
      is correct but all RV questions are wrong.
"""

from typing import List, Dict, Any
from collections import defaultdict


def normalize_answer(answer: str) -> str:
    """Normalize an answer string for comparison.

    Strips whitespace, removes trailing zeros after decimal, lowercases.
    """
    answer = answer.strip().lower()
    # Remove LaTeX formatting artifacts
    answer = answer.replace("\\$", "").replace("$", "")
    # Try numeric normalization
    try:
        val = float(answer)
        if val == int(val):
            return str(int(val))
        return str(val)
    except (ValueError, OverflowError):
        pass
    return answer


def exact_match_accuracy(predictions: List[str], labels: List[str]) -> float:
    """Compute Exact Match Accuracy (Acc).

    Args:
        predictions: List of predicted answer strings.
        labels: List of ground truth answer strings.

    Returns:
        Accuracy as a float in [0, 1].
    """
    if not predictions:
        return 0.0
    correct = sum(
        1 for p, l in zip(predictions, labels)
        if normalize_answer(p) == normalize_answer(l)
    )
    return correct / len(predictions)


def group_accuracy(
    predictions: List[Dict[str, Any]],
    labels: List[Dict[str, Any]],
    n: int = 5,
) -> float:
    """Compute Group Accuracy@n (GA@n).

    A group is correct only if all n questions in the group are answered correctly.

    Args:
        predictions: List of dicts with 'id' and 'answer' keys.
        labels: List of dicts with 'id' and 'answer' keys.
        n: Number of questions per group.

    Returns:
        GA@n as a float in [0, 1].
    """
    # Build label lookup by (id, question_index)
    label_groups = defaultdict(list)
    for item in labels:
        label_groups[item["id"]].append(item["answer"])

    pred_groups = defaultdict(list)
    for item in predictions:
        pred_groups[item["id"]].append(item["answer"])

    if not label_groups:
        return 0.0

    correct_groups = 0
    total_groups = len(label_groups)

    for qf_id, true_answers in label_groups.items():
        pred_answers = pred_groups.get(qf_id, [])
        # Check if all n answers match
        all_correct = True
        for i, true_ans in enumerate(true_answers[:n]):
            pred_ans = pred_answers[i] if i < len(pred_answers) else ""
            if normalize_answer(pred_ans) != normalize_answer(true_ans):
                all_correct = False
                break
        if all_correct and len(pred_answers) >= min(n, len(true_answers)):
            correct_groups += 1

    return correct_groups / total_groups


def complete_ratio(
    predictions: List[Dict[str, Any]],
    labels: List[Dict[str, Any]],
    n: int = 5,
) -> float:
    """Compute Complete Ratio (CR).

    CR is the fraction of question groups where all RV questions are correct.
    This is equivalent to GA@n but specifically for RV questions (excluding original).

    Args:
        predictions: List of dicts with 'id' and 'answer' keys (RV questions only).
        labels: List of dicts with 'id' and 'answer' keys (RV questions only).
        n: Number of RV questions per group.

    Returns:
        CR as a float in [0, 1].
    """
    return group_accuracy(predictions, labels, n)


def original_only_ratio(
    rv_predictions: List[Dict[str, Any]],
    rv_labels: List[Dict[str, Any]],
    sp_predictions: List[Dict[str, Any]],
    sp_labels: List[Dict[str, Any]],
) -> float:
    """Compute Original Only Ratio (OOR).

    OOR measures the fraction of groups where the model gets the original (SP)
    question correct but ALL RV questions wrong - indicating memorization
    rather than genuine understanding.

    Args:
        rv_predictions: RV question predictions with 'id' and 'answer'.
        rv_labels: RV question labels with 'id' and 'answer'.
        sp_predictions: Original (SP) question predictions with 'id' and 'answer'.
        sp_labels: Original (SP) question labels with 'id' and 'answer'.

    Returns:
        OOR as a float in [0, 1].
    """
    # Check SP correctness
    sp_correct = {}
    sp_label_map = {item["id"]: item["answer"] for item in sp_labels}
    for item in sp_predictions:
        qf_id = item["id"]
        if qf_id in sp_label_map:
            sp_correct[qf_id] = (
                normalize_answer(item["answer"]) == normalize_answer(sp_label_map[qf_id])
            )

    # Check RV correctness per group
    rv_label_groups = defaultdict(list)
    for item in rv_labels:
        rv_label_groups[item["id"]].append(item["answer"])

    rv_pred_groups = defaultdict(list)
    for item in rv_predictions:
        rv_pred_groups[item["id"]].append(item["answer"])

    if not sp_correct:
        return 0.0

    oor_count = 0
    total = len(sp_correct)

    for qf_id, is_sp_correct in sp_correct.items():
        if not is_sp_correct:
            continue

        # Check if ALL RV questions are wrong
        true_answers = rv_label_groups.get(qf_id, [])
        pred_answers = rv_pred_groups.get(qf_id, [])

        all_rv_wrong = True
        for i, true_ans in enumerate(true_answers):
            pred_ans = pred_answers[i] if i < len(pred_answers) else ""
            if normalize_answer(pred_ans) == normalize_answer(true_ans):
                all_rv_wrong = False
                break

        if all_rv_wrong and true_answers:
            oor_count += 1

    return oor_count / total


def compute_all_metrics(
    rv_predictions: List[Dict[str, Any]],
    rv_labels: List[Dict[str, Any]],
    sp_predictions: List[Dict[str, Any]] = None,
    sp_labels: List[Dict[str, Any]] = None,
    n: int = 5,
) -> Dict[str, float]:
    """Compute all four RV-Bench metrics.

    Args:
        rv_predictions: RV question predictions.
        rv_labels: RV question labels.
        sp_predictions: Original question predictions (optional, needed for OOR).
        sp_labels: Original question labels (optional, needed for OOR).
        n: Number of questions per group.

    Returns:
        Dict with keys 'acc', 'ga_n', 'cr', 'oor'.
    """
    # Flatten for Acc
    pred_answers = [item["answer"] for item in rv_predictions]
    true_answers = [item["answer"] for item in rv_labels]

    results = {
        "acc": exact_match_accuracy(pred_answers, true_answers),
        f"ga@{n}": group_accuracy(rv_predictions, rv_labels, n),
        "cr": complete_ratio(rv_predictions, rv_labels, n),
    }

    if sp_predictions is not None and sp_labels is not None:
        results["oor"] = original_only_ratio(
            rv_predictions, rv_labels, sp_predictions, sp_labels
        )
    else:
        results["oor"] = None

    return results
