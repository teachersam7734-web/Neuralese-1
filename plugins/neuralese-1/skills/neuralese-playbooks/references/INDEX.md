# Master prompt index

Find the number, then open the file and copy that block. Fill the {placeholders}.

| ID | Name | Use when | File |
|---|---|---|---|
| MP-01 | Intent Extractor ("integrated thought clarifier") | the user has a vague idea and needs to discover what they actually want. | `02-specifications.md` |
| MP-02 | Spec Writer | intent is clear enough to write down. | `02-specifications.md` |
| MP-03 | Spec Linter | before anyone builds from a spec or a system prompt. | `02-specifications.md` |
| MP-04 | Spec Consistency and Conflict Checker (the "type checker") | two or more specs, policies, AGENTS.md files or system prompts apply at once. | `02-specifications.md` |
| MP-05 | Clause-to-Challenge-Prompts (unit tests for a spec) | you want the spec to carry its own success criteria. | `02-specifications.md` |
| MP-06 | Spec Compliance Grader (LLM judge) | grading outputs against the spec. Run it in a **fresh chat or separate agent** that did not produce the output. | `02-specifications.md` |
| MP-07 | Spec-to-Artifacts Compiler | one source of truth should produce many outputs. | `02-specifications.md` |
| MP-08 | Constitution / AGENTS.md Generator | setting up persistent guidance for a coding or work agent (`AGENTS.md`, `CLAUDE.md`, custom instructions, project instructions). | `02-specifications.md` |
| MP-09 | Anti-Sycophancy Clause Pack and Test | you want honest assistance instead of flattery. Paste into custom instructions or a system prompt. | `02-specifications.md` |
| MP-10 | Spec-First Feature Kickoff | starting any non-trivial feature, especially with a coding agent. | `02-specifications.md` |
| MP-11 | Agent-or-Workflow Gate | choosing an architecture before building anything. | `03-agents.md` |
| MP-12 | Agent System Prompt Template | writing instructions for any autonomous agent. Aim for the "right altitude": specific enough to guide, flexible enough to use judgment. Avoid both brittle if-else scripts and vague slogans. | `03-agents.md` |
| MP-13 | Tool Description Writer | defining a new tool, or an agent keeps misusing one. | `03-agents.md` |
| MP-14 | Tool Set Auditor | the agent has many tools or picks the wrong one. | `03-agents.md` |
| MP-15 | Orchestrator Delegation Brief | a lead agent hands work to a subagent (or you hand work to a second chat). | `03-agents.md` |
| MP-16 | Effort-Scaling Rules Block | an orchestrator over- or under-spends on tasks. | `03-agents.md` |
| MP-17 | Think-Like-Your-Agent Audit | an agent does something that seems senseless. | `03-agents.md` |
| MP-18 | Trajectory Debugger | a run failed and you have the log. | `03-agents.md` |
| MP-19 | Budget-Aware Agent Clause | the task has real limits on tokens, time or money. | `03-agents.md` |
| MP-20 | Evaluator-Optimizer Loop | criteria are clear and feedback measurably improves the output. | `03-agents.md` |
| MP-21 | Router | requests fall into distinct types that need different handling. | `03-agents.md` |
| MP-22 | Parallel Sectioning and Voting | work splits into independent parts, or one attempt is not reliable enough. | `03-agents.md` |
| MP-23 | Context Audit | quality drops or the always-loaded context has grown. | `04-context-harness.md` |
| MP-24 | Context Budget Policy Block | an agent works with large files, logs or document sets. | `04-context-harness.md` |
| MP-25 | Compaction / Handoff Summary | a chat is getting long, before starting a fresh one. Works in both Claude and ChatGPT. | `04-context-harness.md` |
| MP-26 | Initializer Agent | starting a project that will span many sessions. | `04-context-harness.md` |
| MP-27 | Session-Start Worker Protocol | opening any later session on that project. | `04-context-harness.md` |
| MP-28 | Progress File and Feature List Schema | you need state that survives between sessions. | `04-context-harness.md` |
| MP-29 | SKILL.md Writer | you have explained the same procedure more than twice. | `04-context-harness.md` |
| MP-30 | CLI-Instead-of-MCP Converter | a large MCP server is used for only a few operations and you have a shell. | `04-context-harness.md` |
| MP-31 | Harness Extension Builder (Pi-style) | your harness is extensible and lacks a feature you need. | `04-context-harness.md` |
| MP-32 | Permission and Lethal-Trifecta Security Review | before giving an agent private data, web access or the ability to send anything. | `04-context-harness.md` |
| MP-33 | Agent-Suitability Scoping Gate | before handing a task to an agent. | `04-context-harness.md` |
| MP-34 | Critical-Code Review Protocol | reviewing generated code. Run in a fresh context. | `04-context-harness.md` |
| MP-35 | Issue / PR Triage Filter | contributions arrive faster than you can review them. | `04-context-harness.md` |
| MP-36 | Ambition Upgrade (all four dimensions) | a request feels small compared with what you actually want. | `05-ambition.md` |
| MP-37 | Speed Loop (measured "100x" attempt) | something measurable is too slow. | `05-ambition.md` |
| MP-38 | Altitude Ladder | you keep handing the model the same kind of task. | `05-ambition.md` |
| MP-39 | Depth Rewriter | quality matters more than size. | `05-ambition.md` |
| MP-40 | Assumption Challenger and New-Knowledge Hunt | a decision rests on a belief nobody has tested. | `05-ambition.md` |
| MP-41 | Range Crew | the work needs ideas from outside its usual field. | `05-ambition.md` |
| MP-42 | Outside Judge Protocol | before any work where 'looks good' is not enough. | `05-ambition.md` |
| MP-43 | Fuzzy-Goal Ambition | you want something much better but cannot say what better is. | `05-ambition.md` |
| MP-44 | Persistent-Mode Grind Contract | a long autonomous run. | `05-ambition.md` |
| MP-45 | Honest Ceiling Report (anti-fabrication guard) | any prompt with an aggressive target. | `05-ambition.md` |
| MP-46 | Prompt Reviewer | before reusing or sharing a prompt. | `06-craft.md` |
| MP-47 | Long-Document Q&A (quote first) | answering from long documents. | `06-craft.md` |
| MP-48 | Few-Shot Example Builder | output format or style keeps drifting. | `06-craft.md` |
| MP-49 | Universal XML Skeleton | writing a new non-trivial prompt from scratch. | `06-craft.md` |
| MP-50 | Agentic Control Blocks for ChatGPT (also usable in Claude) | an agent stops too early, searches too long or works silently. | `06-craft.md` |
| MP-51 | Explore, Plan, Code, Commit | changing code in an unfamiliar area. | `06-craft.md` |
| MP-52 | Meta-Prompt (optimizer) | a prompt fails repeatedly on real inputs. | `06-craft.md` |
| MP-53 | Verification-First Coding | behavior can be tested. | `06-craft.md` |
| MP-54 | Deep Research Mode | a decision depends on current, sourced information. | `06-craft.md` |
| MP-55 | Hypothesis-Driven Debugging | the cause of a bug is unknown. | `06-craft.md` |
| MP-56 | Talk-It-Out Brief | you have a rough or dictated idea. | `06-new-prompting.md` |
| MP-57 | Oversized Target | tidy improvements are not enough and exploring is safe (a branch or copy). | `06-new-prompting.md` |
| MP-58 | Vocabulary Translator | you know what feels wrong but not what it is called. Save it as a standing instruction if you build often. | `06-new-prompting.md` |
| MP-59 | Show-Don't-Tell | you can attach a screenshot, recording or audio. | `06-new-prompting.md` |
| MP-60 | Prove It Ending | ending any build or fix request. Paste as the last lines. | `06-new-prompting.md` |
| MP-61 | Exit Handover | the same failure has repeated, context is crowded, or you switch tools. | `06-new-prompting.md` |
| MP-62 | Bounded Swarm | the work has parts that do not depend on each other. | `06-new-prompting.md` |
| MP-63 | Funnel Mapper | you keep hand-checking the same kind of output. | `06-new-prompting.md` |
| MP-64 | Approval Audit | you approve the same actions repeatedly. | `06-new-prompting.md` |
| MP-65 | Stale-Instruction Audit | a model got newer than your instruction files. | `06-new-prompting.md` |
| MP-66 | Test My Theory | you are about to tell a model what the cause is. | `06-new-prompting.md` |
| MP-67 | Write For The Reader | turning messy notes into something others will see. | `06-new-prompting.md` |
| MP-68 | Time-Boxed Job | speed or polish matters and you want the model to plan around it. | `06-new-prompting.md` |
