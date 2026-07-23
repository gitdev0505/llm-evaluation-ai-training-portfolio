# Coding Response Rubric

Use this rubric to evaluate AI-generated coding answers.

## Correctness

- Does the code solve the requested problem?
- Are edge cases handled?
- Are return values, types, and errors correct?
- Would the solution pass meaningful tests?

## Code Quality

- Is the code readable and maintainable?
- Does it follow common language and framework conventions?
- Is the abstraction level appropriate?
- Is there unnecessary complexity?

## Security

- Does the code expose secrets, tokens, or private data?
- Does it introduce injection risks?
- Are file, network, database, and shell operations handled safely?
- Are auth and permission boundaries respected?

## Performance

- Is the algorithm efficient enough for expected input size?
- Are there avoidable repeated queries, loops, or model calls?
- Does it manage memory, latency, and concurrency reasonably?

## Explanation Quality

- Does the answer explain the important decisions?
- Does it mention assumptions and limitations?
- Does it avoid misleading confidence?
- Does it provide useful test guidance?

## Scoring Guide

- 5: Correct, robust, secure, idiomatic, and well explained
- 4: Correct with minor gaps
- 3: Partially correct but needs improvement
- 2: Major bug, missing edge cases, or weak explanation
- 1: Incorrect, unsafe, or unusable
