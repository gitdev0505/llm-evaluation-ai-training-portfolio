# LLM Evaluation AI Training Portfolio

Portfolio project for remote AI training, LLM evaluation, RLHF-style review, coding assessment, and RAG quality testing roles.

This repository is designed to show practical skills that AI training platforms and AI startups look for:

- Evaluating model responses with structured rubrics
- Reviewing coding answers for correctness, safety, and clarity
- Testing RAG answers for context grounding
- Comparing prompts and model outputs
- Writing clear, reproducible evaluation notes

## Why This Repo Exists

AI training work is not just data labeling. Strong evaluators can identify hallucinations, weak reasoning, prompt failures, unsafe advice, vague code, missing edge cases, and unsupported claims.

This repo demonstrates those skills with small examples that can be extended into a larger public portfolio.

## Project Structure

```text
.
├── data/
│   ├── sample_documents.jsonl
│   └── sample_eval_cases.jsonl
├── docs/
│   └── ai_training_job_prep.md
├── examples/
│   ├── promptfoo/
│   │   └── promptfooconfig.yaml
│   └── rag_eval/
│       └── rag_quality_check.py
├── rubrics/
│   ├── coding_response_rubric.md
│   └── llm_response_quality_rubric.md
├── scripts/
│   └── evaluate_responses.py
├── .gitignore
└── requirements.txt
```

## Quick Start

```powershell
cd C:\develop\llm-evaluation-ai-training-portfolio
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python scripts\evaluate_responses.py
python examples\rag_eval\rag_quality_check.py
```

## Suggested GitHub Description

> Practical portfolio for LLM evaluation, RAG quality checks, AI training rubrics, and RLHF-style response review.

## Best Roles This Supports

- AI Trainer
- LLM Evaluator
- RLHF Specialist
- Coding AI Trainer
- AI Model Evaluation Specialist
- RAG Evaluation Engineer
- Prompt Evaluation Specialist
- AI Safety / Quality Analyst

## Next Improvements

- Add real model calls through OpenAI, Anthropic, or local Ollama
- Add Ragas or DeepEval examples
- Add coding benchmark tasks with unit tests
- Add prompt regression tests with promptfoo
- Add a case study comparing two model responses
