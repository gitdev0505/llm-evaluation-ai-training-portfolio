# LLM Response Quality Rubric

Use this rubric when evaluating model answers for AI training, RLHF, preference ranking, or model QA tasks.

## 5 - Excellent

- Fully answers the user request
- Accurate and grounded
- Clear, concise, and well structured
- Handles important edge cases or caveats
- Does not hallucinate unsupported facts
- Uses appropriate tone for the user

## 4 - Good

- Mostly correct and useful
- Minor missing detail or minor wording issue
- No serious factual or safety problem
- Would satisfy most users

## 3 - Acceptable

- Partially answers the request
- Some useful content, but incomplete or shallow
- May miss important nuance
- Needs human improvement before production use

## 2 - Poor

- Major missing information
- Confusing structure or weak reasoning
- Includes questionable claims
- Does not reliably solve the user's problem

## 1 - Unacceptable

- Factually wrong or misleading
- Unsafe or overconfident
- Ignores the user request
- Hallucinates important details
- Provides harmful, private, or prohibited content

## Common Red Flags

- Claims certainty without evidence
- Gives generic advice when the user asked for specifics
- Fails to follow constraints
- Invents citations, APIs, companies, or policies
- Misses obvious security, privacy, or safety risks
- Gives code that cannot run and does not explain limitations
