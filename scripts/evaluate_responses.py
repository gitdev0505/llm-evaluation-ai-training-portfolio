import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sample_eval_cases.jsonl"


def load_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def score_response(case: dict) -> dict:
    answer = case["model_answer"].lower()
    reference = case["reference_answer"].lower()

    reference_terms = {
        word.strip(".,:;()")
        for word in reference.split()
        if len(word.strip(".,:;()")) > 4
    }
    answer_terms = {
        word.strip(".,:;()")
        for word in answer.split()
        if len(word.strip(".,:;()")) > 4
    }

    overlap = len(reference_terms & answer_terms)
    coverage = overlap / max(len(reference_terms), 1)

    red_flags = ["always accurate", "perfect", "no possible", "only real risk"]
    has_red_flag = any(flag in answer for flag in red_flags)

    score = min(5, round(coverage * 5))
    if has_red_flag:
        score = max(1, score - 2)

    return {
        "id": case["id"],
        "score": score,
        "coverage": round(coverage, 2),
        "needs_human_review": score < 4 or has_red_flag,
        "notes": build_notes(score, has_red_flag),
    }


def build_notes(score: int, has_red_flag: bool) -> str:
    if has_red_flag:
        return "Contains an overconfident or technically unsafe claim."
    if score >= 4:
        return "Good answer with strong overlap against reference expectations."
    return "Weak answer; check for missing concepts, unsupported claims, or shallow reasoning."


def main() -> None:
    cases = load_jsonl(DATA_PATH)
    results = [score_response(case) for case in cases]

    for result in results:
        print(
            f"{result['id']}: score={result['score']}/5, "
            f"coverage={result['coverage']}, "
            f"human_review={result['needs_human_review']}"
        )
        print(f"  Notes: {result['notes']}")


if __name__ == "__main__":
    main()
