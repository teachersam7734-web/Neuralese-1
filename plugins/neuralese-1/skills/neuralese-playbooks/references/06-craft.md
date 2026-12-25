# PART 6 — GENERAL PROMPTING CRAFT FOR CLAUDE AND CHATGPT

## Contents
- 6.1 Ten rules
- 6.2 Claude notes
- 6.3 ChatGPT notes (GPT-5 guide)
- 6.4 Where to put instructions
- MASTER PROMPTS — CRAFT AND WORKFLOWS
- Prompts MP-46 to MP-55

## 6.1 Ten rules

1. **Be clear and specific.** Treat the model as a brilliant new employee who lacks your context (Anthropic's framing).
2. **Colleague test:** if a colleague with no background would be confused, so will the model.
3. **Give the reason** behind instructions.
4. **Say what to do**, not only what to avoid.
5. **Use 3–5 relevant, diverse examples** when format or style matters.
6. **Separate parts with tags or headings** (instructions, context, examples, input).
7. **Long documents first, question last.** Ask for relevant quotes before the answer.
8. **Set a role** in one precise sentence.
9. **Specify the output**: format, length, audience.
10. **Iterate on real failures**, and test changes on several inputs, not one.

## 6.2 Claude notes

- XML tags help it separate instructions, data and examples. No tag names are magic; be consistent.
- Current models follow instructions quite literally: state the scope ("apply to every section"), and say whether you want action or only advice.
- Use effort/thinking settings for hard problems; prompt explicitly for concision when you want short output.
- Aggressive ALL-CAPS emphasis written for older models can cause over-reaction; state rules calmly.
- Anthropic publishes separate guides per model (Fable, Opus, Sonnet, Haiku); check the one you use.

## 6.3 ChatGPT notes (GPT-5 guide)

- **Reasoning effort** and **verbosity** are separate controls where available.
- Control **eagerness**: context-gathering budgets and stop criteria to reduce it; persistence instructions to increase it.
- **Tool preambles** (restate goal, outline plan, narrate progress, summarize) improve followability.
- Contradictory instructions are costly because the model spends reasoning trying to reconcile them.
- For API agents, OpenAI recommends the Responses API so reasoning carries across tool calls.
- Product details change often; check current model docs.

## 6.4 Where to put instructions

| Persistence | Claude | ChatGPT |
|---|---|---|
| All chats | personal preferences | custom instructions |
| One project | Project instructions | Project instructions |
| Repeatable procedure | Skill | Skill, custom GPT or reusable prompt, depending on plan |
| Coding agent | CLAUDE.md / AGENTS.md | AGENTS.md (Codex) |

(Feature availability varies by plan and changes; confirm in the product.)

---

## MASTER PROMPTS — CRAFT AND WORKFLOWS

### MP-46 — Prompt Reviewer

**Use when:** before reusing or sharing a prompt.

```text
<prompt_under_review>[PASTE]</prompt_under_review>
<intended_outcome>[..]</intended_outcome>
Do not execute it. Act as a capable newcomer reading it cold. List what you would have to guess, what contradicts, what is missing (audience, purpose, format, done-criteria, constraints), and what is unnecessary. Then give an improved version and explain each change in one line.
```

### MP-47 — Long-Document Q&A (quote first)

**Use when:** answering from long documents.

```text
<documents>
<document index="1"><source>[NAME]</source><content>[..]</content></document>
</documents>
<question>[..]</question>
First extract the passages relevant to the question, each with its source, in <quotes>. Then answer in <answer> using only those passages; label any outside knowledge. If the documents do not contain the answer, say so.
```

### MP-48 — Few-Shot Example Builder

**Use when:** output format or style keeps drifting.

```text
I need examples to steer [TASK]. Desired qualities: [..]. Real sample: [..].
Write 5 examples that differ in topic, length, difficulty and edge cases but share the qualities. Then check them for accidental patterns (same opening, same length, same structure) a model might copy, and fix them. Wrap in <examples><example>…</example></examples>.
```

### MP-49 — Universal XML Skeleton

**Use when:** writing a new non-trivial prompt from scratch.

```text
<role>[one sentence]</role>
<context>[background and why this matters]</context>
<task>[the outcome wanted]</task>
<inputs>[data, documents]</inputs>
<requirements>[must / must not, with reasons]</requirements>
<examples>[optional]</examples>
<process>[only if the order matters]</process>
<verification>[how to check before answering]</verification>
<output_format>[structure, length, audience]</output_format>
<if_unsure>[ask one question | state assumption and continue]</if_unsure>
```

### MP-50 — Agentic Control Blocks for ChatGPT (also usable in Claude)

**Use when:** an agent stops too early, searches too long or works silently.

Pick ONE of the first two.

```text
<persistence>
Keep working until the request is fully resolved. If uncertain, investigate or choose the most reasonable assumption, proceed, and record it. Still stop for approval before destructive, costly or external actions.
</persistence>
```

```text
<context_gathering>
Get enough context quickly: one parallel batch of targeted searches, then act. Stop when you can name exactly what to change. Search again only if verification fails or something new appears. Budget: [N] tool calls.
</context_gathering>
```

```text
<tool_preambles>
Before acting, restate the goal in one sentence and give a short plan. Give brief progress notes at milestones. End with what was done, how it was verified, and what remains.
</tool_preambles>
```

### MP-51 — Explore, Plan, Code, Commit

**Use when:** changing code in an unfamiliar area.

*(Anthropic's recommended Claude Code rhythm; works with any coding agent.)*

```text
EXPLORE: Read [AREA] and explain how it works today. Change nothing.
PLAN: For [CHANGE], list files, approach, risks and verification. Wait for approval.
CODE: Implement the approved plan. Write and run tests. If the plan proves wrong, stop and re-plan.
COMMIT: Descriptive message; summarize for a reviewer.
```

A useful second opinion: paste the plan into a fresh chat and say "Review this as a skeptical staff engineer. What will go wrong?"

### MP-52 — Meta-Prompt (optimizer)

**Use when:** a prompt fails repeatedly on real inputs.

```text
<current_prompt>[..]</current_prompt>
<failures>[input → bad output → what I wanted, at least 3]</failures>
<successes>[cases that must keep working]</successes>
Diagnose the common cause. Propose the smallest general edit (no special-casing of my examples). Predict its effect on each failure and success. Give the new prompt and two new test inputs likely to break it.
```

### MP-53 — Verification-First Coding

**Use when:** behavior can be tested.

```text
Implement [BEHAVIOR]. First write tests that express it, including [EDGE CASES], run them, and show them failing. Then implement until they pass without editing the tests. Run the linter/type check/build. Paste the commands and output. For UI, take a screenshot, compare with [REFERENCE], list differences and fix them.
```

### MP-54 — Deep Research Mode

**Use when:** a decision depends on current, sourced information.

```text
Research question: [..]. Decision it informs: [..]. Time window: [..].
1. Break it into sub-questions and say what evidence would answer each.
2. Search broad, then narrow. Prefer primary sources; note dates.
3. For each key claim give a link; mark single-source and vendor claims.
4. Actively search for disconfirming evidence and report disagreements.
5. Output: direct answer, confidence, evidence, what is unknown, sources.
Never cite anything you did not open or retrieve.
```

### MP-55 — Hypothesis-Driven Debugging

**Use when:** the cause of a bug is unknown.

```text
Symptom: [..]. Expected: [..]. Recent changes: [..]. Logs: [..].
Do not fix yet. Reproduce it. List 3-5 hypotheses ranked by likelihood, each with the cheapest test that would disprove it. Run tests one at a time. When the root cause is confirmed by evidence, propose the minimal fix and a regression test.
```
