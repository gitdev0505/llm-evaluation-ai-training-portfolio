import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DOCS_PATH = ROOT / "data" / "sample_documents.jsonl"


QUESTION = "What are common risks when using LLMs in production?"
ANSWER = (
    "Common risks include hallucination, prompt injection, data leakage, biased outputs, "
    "latency, cost, and weak observability."
)


def load_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def tokenize(text: str) -> set[str]:
    return {
        word.strip(".,:;()").lower()
        for word in text.split()
        if len(word.strip(".,:;()")) > 3
    }


def retrieve(question: str, documents: list[dict], top_k: int = 1) -> list[dict]:
    question_terms = tokenize(question)

    scored_docs = []
    for document in documents:
        doc_terms = tokenize(document["text"])
        score = len(question_terms & doc_terms)
        scored_docs.append((score, document))

    ranked_docs = sorted(scored_docs, key=lambda item: item[0], reverse=True)
    return [doc for _, doc in ranked_docs[:top_k]]


def groundedness_score(answer: str, context: str) -> float:
    answer_terms = tokenize(answer)
    context_terms = tokenize(context)
    return round(len(answer_terms & context_terms) / max(len(answer_terms), 1), 2)


def main() -> None:
    documents = load_jsonl(DOCS_PATH)
    retrieved_docs = retrieve(QUESTION, documents)
    context = " ".join(doc["text"] for doc in retrieved_docs)
    groundedness = groundedness_score(ANSWER, context)

    print(f"Question: {QUESTION}")
    print(f"Retrieved document: {retrieved_docs[0]['title']}")
    print(f"Answer: {ANSWER}")
    print(f"Groundedness score: {groundedness}")

    if groundedness < 0.6:
        print("Review needed: answer may include claims not supported by retrieved context.")
    else:
        print("Pass: answer is mostly grounded in retrieved context.")


if __name__ == "__main__":
    main()
