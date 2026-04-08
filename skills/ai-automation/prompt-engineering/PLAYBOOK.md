# PLAYBOOK: PROMPT ENGINEERING

## Step 1 — Define the Task Precisely
- What exactly should the AI produce?
- What does "good" look like? (collect 3-5 examples)
- What does "bad" look like? (collect failure modes)

## Step 2 — Structure the Prompt
1. **Role:** "You are a [specific role] with expertise in [domain]."
2. **Context:** Background information the AI needs
3. **Task:** Clear, specific instruction
4. **Format:** Exact output structure (JSON, markdown, bullets, etc.)
5. **Constraints:** What to avoid, length limits, tone requirements
6. **Examples:** 2-3 input/output pairs

## Step 3 — Add Guardrails
- "Do NOT include [common AI mistakes]"
- "If you're unsure about [X], say so instead of guessing"
- "Always [quality standard]"
- "Never [failure mode]"

## Step 4 — Test and Iterate
- Run on 5-10 diverse real inputs
- Score outputs on accuracy, tone, format, usefulness
- Identify patterns in failures
- Adjust prompt and re-test

## Step 5 — Templatize
- Turn proven prompts into reusable templates
- Add variable placeholders for dynamic inputs
- Document when to use each template
- Version control your prompts
