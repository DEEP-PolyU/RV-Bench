"""Utility functions for RV question generation."""

import importlib
import os
import json
from typing import List, Dict, Any, Optional


def discover_question_functions(source: str, qf_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Discover question function modules based on source and optional ID filter.

    Args:
        source: One of 'all', 'math', 'leetcode'.
        qf_id: Optional specific question function ID (e.g., 'math_001').

    Returns:
        List of dicts with keys 'module_path', 'qf_id', 'source'.
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    qf_dir = os.path.join(base_dir, "question_functions")
    results = []

    if qf_id:
        # Parse specific ID
        if qf_id.startswith("math_"):
            sources = [("math", f"qf_{qf_id}")]
        elif qf_id.startswith("lc_"):
            sources = [("leetcode", f"qf_{qf_id}")]
        else:
            raise ValueError(f"Invalid qf_id format: {qf_id}. Expected 'math_XXX' or 'lc_XXX'.")
    else:
        sources = []
        if source in ("all", "math"):
            math_dir = os.path.join(qf_dir, "math")
            for f in sorted(os.listdir(math_dir)):
                if f.startswith("qf_math_") and f.endswith(".py"):
                    sources.append(("math", f[:-3]))
        if source in ("all", "leetcode"):
            lc_dir = os.path.join(qf_dir, "leetcode")
            for f in sorted(os.listdir(lc_dir)):
                if f.startswith("qf_lc_") and f.endswith(".py"):
                    sources.append(("leetcode", f[:-3]))

    for src, module_name in sources:
        module_path = f"question_functions.{src}.{module_name}"
        # Extract the ID portion (e.g., 'math_001' from 'qf_math_001')
        extracted_id = module_name.replace("qf_", "")
        results.append({
            "module_path": module_path,
            "qf_id": extracted_id,
            "source": src,
        })

    return results


def load_question_class(module_path: str):
    """Dynamically import a module and return its Question class.

    Args:
        module_path: Dotted module path (e.g., 'question_functions.math.qf_math_001').

    Returns:
        The Question class from the module.
    """
    module = importlib.import_module(module_path)
    if not hasattr(module, "Question"):
        raise AttributeError(f"Module {module_path} does not have a 'Question' class.")
    return module.Question


def save_questions(questions: List[Dict[str, Any]], output_path: str) -> None:
    """Save generated questions to a JSON file.

    Args:
        questions: List of question dicts.
        output_path: Path to the output JSON file.
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(questions)} questions to {output_path}")
