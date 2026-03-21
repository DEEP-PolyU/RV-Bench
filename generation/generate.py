"""Batch generation script for RV questions.

Usage:
    # Generate all RV questions
    python -m generation.generate --source all --num_per_group 5 --seed 42 --output_dir ./data

    # Generate only MATH RV questions
    python -m generation.generate --source math --num_per_group 5 --seed 42

    # Generate for a specific question function
    python -m generation.generate --qf_id math_001 --num_per_group 10
"""

import argparse
import random
import time
import sys
import os

# Ensure the project root is on the path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from generation.config import (
    NUM_PER_GROUP,
    DEFAULT_SEED,
    MAX_ITERATIONS,
    MAX_TIME_PER_QUESTION,
    DEFAULT_OUTPUT_DIR,
)
from generation.utils import discover_question_functions, load_question_class, save_questions


def generate_for_qf(module_path: str, qf_id: str, num_per_group: int) -> list:
    """Generate RV questions for a single question function.

    Args:
        module_path: Dotted module path to the question function.
        qf_id: Question function ID string.
        num_per_group: Number of unique questions to generate.

    Returns:
        List of generated question dicts.
    """
    QuestionClass = load_question_class(module_path)
    question_obj = QuestionClass()
    generated_questions = []
    seen = set()

    for q_num in range(num_per_group):
        iteration = 0
        start_time = time.time()

        while True:
            iteration += 1
            if iteration > MAX_ITERATIONS:
                print(f"  Warning: Exceeded max iterations for {qf_id}, question {q_num + 1}. Skipping.")
                break
            if time.time() - start_time > MAX_TIME_PER_QUESTION:
                print(f"  Warning: Exceeded max time for {qf_id}, question {q_num + 1}. Skipping.")
                break

            try:
                question_obj.initialization()
                result = question_obj.generation()
                question_text = result["Question"]
                answer_text = str(result["Answer"])
                key = (question_text, answer_text)

                if key not in seen:
                    seen.add(key)
                    generated_questions.append({
                        "id": qf_id,
                        "question": question_text,
                        "answer": answer_text,
                    })
                    break
            except Exception as e:
                print(f"  Error in {qf_id}: {e}")
                break

    return generated_questions


def main():
    parser = argparse.ArgumentParser(description="Generate RV questions from question functions.")
    parser.add_argument("--source", type=str, default="all",
                        choices=["all", "math", "leetcode"],
                        help="Source of question functions to use.")
    parser.add_argument("--qf_id", type=str, default=None,
                        help="Specific question function ID (e.g., math_001, lc_005).")
    parser.add_argument("--num_per_group", type=int, default=NUM_PER_GROUP,
                        help=f"Number of RV questions per question function (default: {NUM_PER_GROUP}).")
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED,
                        help=f"Random seed for reproducibility (default: {DEFAULT_SEED}).")
    parser.add_argument("--output_dir", type=str, default=DEFAULT_OUTPUT_DIR,
                        help=f"Output directory for generated data (default: {DEFAULT_OUTPUT_DIR}).")
    args = parser.parse_args()

    random.seed(args.seed)

    # Discover question functions
    if args.qf_id:
        qf_list = discover_question_functions(source="all", qf_id=args.qf_id)
    else:
        qf_list = discover_question_functions(source=args.source)

    print(f"Found {len(qf_list)} question function(s) to process.")

    math_questions = []
    leetcode_questions = []

    for qf_info in qf_list:
        module_path = qf_info["module_path"]
        qf_id = qf_info["qf_id"]
        source = qf_info["source"]
        print(f"Processing {qf_id} ({source})...")

        questions = generate_for_qf(module_path, qf_id, args.num_per_group)

        if source == "math":
            math_questions.extend(questions)
        else:
            leetcode_questions.extend(questions)

    # Save results
    os.makedirs(args.output_dir, exist_ok=True)

    if math_questions:
        save_questions(math_questions, os.path.join(args.output_dir, "math_rv.json"))
    if leetcode_questions:
        save_questions(leetcode_questions, os.path.join(args.output_dir, "leetcode_rv.json"))

    total = len(math_questions) + len(leetcode_questions)
    print(f"\nGeneration complete. Total questions: {total}")
    if math_questions:
        print(f"  MATH-RV: {len(math_questions)}")
    if leetcode_questions:
        print(f"  LeetCode-RV: {len(leetcode_questions)}")


if __name__ == "__main__":
    main()
