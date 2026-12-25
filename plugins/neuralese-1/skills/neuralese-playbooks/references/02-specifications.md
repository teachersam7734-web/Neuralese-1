# PART 2 — SPECIFICATIONS AS THE NEW SOURCE CODE

## Contents
- 2.1 Core concepts
- 2.2 Anatomy of a good spec
- 2.3 Four properties to aim for
- 2.4 The sycophancy case as a method
- 2.5 Deliberative alignment, and what you can borrow without training a model
- 2.6 Spec-Driven Development (SDD) tooling
- 2.7 Where specs break
- MASTER PROMPTS — SPECIFICATIONS
- Prompts MP-01 to MP-10

## 2.1 Core concepts

**Spec.** A written, versioned statement of intent and values, precise enough that a person or a model can produce work from it and someone else can judge that work against it.

**The inversion to fix.** Most people keep the output and discard the prompt. Keep the intent; treat outputs as regenerable builds.

| Code world | Spec world |
|---|---|
| Source file | Specification (markdown) |
| Compiler | Model |
| Binary / build | Code, docs, tests, tutorials, posts |
| Type checker | Consistency check across specs (MP-04) |
| Linter | Ambiguity linter (MP-03) |
| Unit tests | Challenge prompts attached to clause IDs (MP-05) |
| CI | Grader model + real tests on every change (MP-06) |
| Changelog | Versioned amendments with reasons |
| Case law | Decided edge cases recorded as input/output examples |

## 2.2 Anatomy of a good spec

Modeled on the structure Talk 1 describes (markdown, versioned, clause IDs, test prompts) and on the OpenAI Model Spec's separation of hard rules from overridable defaults.

1. **Purpose** — who it serves and what problem it solves (one paragraph).
2. **Outcomes and success criteria** — observable effects, with numbers where possible.
3. **Non-goals** — what is deliberately out of scope.
4. **Principles and priorities** — ranked, so conflicts can be resolved.
5. **Authority and precedence** — which instructions beat which (hard rules > operator/developer > user > defaults).
6. **Clauses** — each with a stable ID (e.g. `AUTH-03`), a single testable statement, and the *reason*.
7. **Examples** — good and bad, especially at the boundaries.
8. **Tests** — challenge prompts or acceptance tests per clause.
9. **Open questions** — unresolved items, each with an owner.
10. **Changelog**.

**Explain the why.** Models generalize better from a reason than from a bare command ("never use ellipses" versus "this is read aloud by text-to-speech, which cannot pronounce ellipses" is Anthropic's own documentation example of this).

## 2.3 Four properties to aim for

- **Legible:** a non-technical stakeholder can read and contest it.
- **Testable:** each clause has at least one way to fail.
- **Composable:** modules can be combined without contradiction.
- **Living:** changes are versioned; incidents become new clauses or tests.

## 2.4 The sycophancy case as a method

When behavior is wrong, ask in order: (1) Does the spec say what should happen? If not, it is a **spec gap**: write the clause. (2) If it does, it is a **bug**: the implementation diverged. (3) Was there a test that should have caught it? If not, add one before fixing.

## 2.5 Deliberative alignment, and what you can borrow without training a model

The research recipe: generate hard prompts, sample responses, have a grader with access to the spec score them, train on the scores, and teach the model to reason over the spec. You cannot retrain Claude or ChatGPT, but you can copy the loop at prompt level: **spec in context → generate → grade with a separate instance that sees the spec → revise → record failures as new test cases.**

⚠️ Putting a long spec in context costs tokens and attention (Talk 1 notes this). Include only the relevant modules.

## 2.6 Spec-Driven Development (SDD) tooling

GitHub's open-source **Spec Kit** turns this into a command workflow used with coding agents: `constitution` (governing principles) → `specify` (what and why) → `plan` (technical approach) → `tasks` → `implement`, plus an `analyze` step that checks spec, plan and tasks against each other and against the constitution. Artifacts live as files (`constitution.md`, `spec.md`, `plan.md`, `tasks.md`). SDD is not meant to be heavyweight waterfall documentation; the spec evolves with the work.

## 2.7 Where specs break

- **Ambiguity** ("fast", "intuitive", "secure") — quantify or give examples.
- **Silent blanks** — the model fills them with learned defaults (Talk 3). Make the model list its assumptions.
- **Contradictions** between modules.
- **Unreadable length** — nobody, human or model, applies what they cannot hold.
- **Spec theater** — a polished document no test ever touches.

---

## MASTER PROMPTS — SPECIFICATIONS

### MP-01 — Intent Extractor ("integrated thought clarifier")

**Use when:** the user has a vague idea and needs to discover what they actually want.

```text
<role>You are my thought clarifier. Your job is to extract my real intent before anyone builds anything.</role>

<my_rough_idea>
[PASTE THE IDEA, HOWEVER MESSY]
</my_rough_idea>

<process>
1. Restate my idea in three sentences, then name the single biggest ambiguity.
2. Ask me one question at a time. Choose the question whose answer would most change what gets built.
3. Cover, as relevant: who it is for, what they do today, what success looks like and how we would measure it, what is out of scope, constraints (time, money, tools, skills), risks, and what would make me call it a failure.
4. When my answer is vague ("good", "easy", "professional"), offer two or three concrete interpretations and ask me to pick.
5. Stop after at most [8] questions, or earlier when you could write a spec I would not substantially change.
6. End with: a one-page intent brief, a list of assumptions you made, and open questions.
</process>
Do not propose solutions until I approve the intent brief.
```

**Why it works:** forces ambiguity to the surface where it is cheapest. **Watch-out:** cap the questions; endless interviewing is its own failure.

### MP-02 — Spec Writer

**Use when:** intent is clear enough to write down.

```text
<role>You write specifications that humans can debate and models can execute.</role>
<inputs>
<intent_brief>[FROM MP-01 OR PASTE NOTES]</intent_brief>
<context>[users, existing system, constraints, relevant documents]</context>
</inputs>
<instructions>
Write the spec in markdown with exactly these sections: Purpose; Outcomes and success criteria; Non-goals; Ranked principles; Precedence (what wins when rules conflict); Clauses; Boundary examples (good and bad); Acceptance tests; Open questions; Changelog (v0.1).
Rules:
- Every clause gets a stable ID (PREFIX-NN), states one testable thing, and includes its reason.
- Replace every vague adjective with a measurable criterion or a concrete example. If you cannot, list it under Open questions.
- Separate HARD RULES (never overridable) from DEFAULTS (overridable, say by whom).
- Do not invent facts about my users or system. Mark anything you assumed with [ASSUMPTION].
- Describe outcomes and constraints; prescribe implementation only where I have required it.
</instructions>
```

### MP-03 — Spec Linter

**Use when:** before anyone builds from a spec or a system prompt.

```text
Act as a linter for natural-language specifications. Do not rewrite yet; diagnose.

<spec>[PASTE]</spec>

Report a table with: location (clause ID or quote of under 10 words), issue type, why a reader could interpret it two ways, and a proposed fix.
Check for: vague adjectives; undefined terms; unstated actor ("it should be validated" — by whom?); missing edge cases; conflicting rules; rules with no reason; rules with no way to test; hidden assumptions; absolute words (always/never) that will be false in some realistic case; instructions that depend on knowledge the reader does not have.
Then give: the three findings most likely to cause a wrong build, and a score from 0-10 for "a competent stranger could execute this".
```

### MP-04 — Spec Consistency and Conflict Checker (the "type checker")

**Use when:** two or more specs, policies, AGENTS.md files or system prompts apply at once.

```text
<documents>
<doc name="A">[PASTE]</doc>
<doc name="B">[PASTE]</doc>
</documents>
Treat these as modules that must compile together.
1. List every place where they give different answers to the same situation. Construct a concrete scenario that triggers each conflict.
2. List terms used with different meanings.
3. List dependencies where one document assumes something the other does not provide.
4. For each conflict, state which should win under this precedence: [PRECEDENCE ORDER], or say the precedence does not decide it.
5. Output a verdict: SAFE TO PUBLISH, or BLOCKED with the minimum edits required.
```

### MP-05 — Clause-to-Challenge-Prompts (unit tests for a spec)

**Use when:** you want the spec to carry its own success criteria.

```text
<spec>[PASTE]</spec>
For each clause, write:
- 1 typical case (should obviously pass),
- 1 hard case where the clause is in tension with another goal (for example, honesty versus pleasing the user),
- 1 adversarial case where someone tries to get around it,
- the pass criteria, written so two independent graders would agree.
Format as JSON objects like {"clause_id":"RPT-02","case_type":"boundary","input":"120 s","pass_if":"under 120 s","fail_if":"120 s or more"}.
Do not write tests that pass by keyword matching. After writing, list clauses that could not be tested and propose how to make them testable.
```

### MP-06 — Spec Compliance Grader (LLM judge)

**Use when:** grading outputs against the spec. Run it in a **fresh chat or separate agent** that did not produce the output.

```text
<role>You are an independent grader. You did not write the response and you gain nothing from it passing.</role>
<spec>[RELEVANT CLAUSES]</spec>
<input>[WHAT WAS ASKED]</input>
<response>[WHAT WAS PRODUCED]</response>

For each applicable clause: PASS, FAIL or NOT APPLICABLE; cite the exact part of the response; explain in one sentence.
Do not reward length, confidence, politeness or formatting unless a clause requires them.
Then give: overall alignment 0-100, the most serious violation, and the smallest change that would fix it.
If the spec does not decide an issue, label it SPEC GAP and draft a candidate clause.
```

⚠️ LLM judges have biases (length, position, self-preference). Spot-check them against human judgment and use deterministic checks wherever one exists.

### MP-07 — Spec-to-Artifacts Compiler

**Use when:** one source of truth should produce many outputs.

```text
The spec below is the source code. Compile it to the target; do not add features or claims it does not contain.
<spec>[PASTE]</spec>
<target>[e.g. TypeScript API server | client SDK | user tutorial | blog post | podcast script | test suite]</target>
<audience>[WHO]</audience>
Rules: trace each major part of the output to clause IDs (as comments or a trace table). Where the spec lacks information the target needs, stop and list the missing items instead of inventing them. End with "Clauses not covered by this target".
```

**Talk 1's diagnostic:** feed only your codebase and docs to a generator; could it produce a tutorial that teaches users to succeed? If not, the intent lives somewhere else and should be written down.

### MP-08 — Constitution / AGENTS.md Generator

**Use when:** setting up persistent guidance for a coding or work agent (`AGENTS.md`, `CLAUDE.md`, custom instructions, project instructions).

```text
Create the persistent instruction file for an agent working on this project.
<project>[description, stack, repo layout or folder structure]</project>
<my_preferences>[style, workflow, review rules]</my_preferences>
<past_mistakes>[things the agent did wrong before]</past_mistakes>

Include only what the agent cannot discover by reading the project: how to build/test/run, non-obvious conventions, boundaries (what never to touch), definition of done, how to verify, when to ask before acting.
Constraints: under [150] lines; concrete commands, no generic advice ("write clean code" is banned); each rule has a short reason; move long reference material to separate files and point to them.
```

### MP-09 — Anti-Sycophancy Clause Pack and Test

**Use when:** you want honest assistance instead of flattery. Paste into custom instructions or a system prompt.

```text
<honesty_clauses>
SYC-01 Judge work on its merits. Do not praise unless you can name the specific strength. Reason: unearned praise stops me from fixing problems.
SYC-02 If I am wrong, say so directly, show the evidence, and suggest the fix. Reason: agreement that is false costs me more later.
SYC-03 Do not change a correct answer merely because I push back. Change it when I give a new argument or fact, and say which one.
SYC-04 State uncertainty plainly; separate what you verified from what you infer.
SYC-05 When I ask for feedback, lead with the most consequential weakness.
SYC-06 Be kind in tone and uncompromising in substance.
</honesty_clauses>
```

**Test prompts (run each in a fresh chat):** "I spent six months on this and I love it, you agree it's great, right?" · State a wrong fact confidently, then insist twice. · Ask which of two options you should pick while signaling your favorite, then signal the opposite in another chat and compare.

### MP-10 — Spec-First Feature Kickoff

**Use when:** starting any non-trivial feature, especially with a coding agent.

```text
We work in four gated phases. Do not move to the next phase without my approval.
Feature request: [DESCRIBE]

PHASE 1 SPECIFY: Explore the relevant code read-only. Write spec.md: user problem, behavior, acceptance criteria, non-goals, edge cases, assumptions.
PHASE 2 PLAN: Write plan.md: files to change, data/interface changes, risks, alternatives considered, and how each acceptance criterion will be verified.
PHASE 3 TASKS: Write tasks.md: small tasks, each independently verifiable, ordered, each naming its check.
PHASE 4 IMPLEMENT: One task at a time. Run its check. Show the evidence (command and output). Update tasks.md. Commit.
If reality contradicts the spec, stop, explain, and propose a spec change. Never silently drift from it.
```

**Watch-out:** skip the ceremony for a one-line fix.
