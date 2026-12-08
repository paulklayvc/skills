# Research Playbook

An agent skill for doing decision-grade research with AI, and for checking research someone else produced. It works with Claude Code, Codex, or another agent that supports skills.

Built on [my article on how to become dangerously good at research](https://x.com/paulklayvc/status/2130079456899252582), which sets out 16 rules from my own work, plus ideas from Harvard, Stanford, and others.

## Install

```bash
npx skills add paulklayvc/skills --skill research-playbook
```

Choose your agent during setup, then ask it to use `research-playbook`. Add `-g` to install across all your projects. See the [full collection](../README.md) for the other skills.

## What it does

Your agent works through nine steps:

1. **Identify the real problem.** Who uses the research, what decision, why now.
2. **Choose a question with a non-obvious answer.** Look for tension, not a summary.
3. **Prioritize by impact.** Drop questions that cannot change the outcome.
4. **Fix the methodology** before seeing any results.
5. **Check sources.** Fit to the question, lateral reading, independence, both citation directions.
6. **Try to break the finding.** Failures, alternative explanations, and the switching value.
7. **Write it up** as claim, evidence, and analysis, with chart titles that state conclusions.
8. **Get a critique from a different model.**
9. **Check citation recall and precision.**

A second mode reviews someone else's research, or an AI-written report, and gives a verdict with the critical claims checked.

## Structure

```
research-playbook/
├── README.md                          # overview, installation, example prompts
├── SKILL.md                           # workflow, output format, guardrails
├── references/
│   ├── sixteen-rules.md               # the 16 rules as a checklist
│   ├── brief-and-plan.md              # decision brief, question card, prioritization, research plan
│   ├── source-verification.md         # lateral reading, independence, both directions, source ledger
│   ├── stress-tests.md                # four groups, alternative explanations, switching value
│   ├── report-structure.md            # report layout, claim-evidence-analysis, charts
│   ├── multi-model-critique.md        # cross-critique procedure and prompt
│   ├── citation-check.md              # recall and precision protocol
│   └── reviewing-research.md          # review mode for someone else's research
└── scripts/
    └── citation_check.py              # recall, precision, and critical-claim checks from a ledger
```

## Example prompts

- "Use research-playbook to research whether usage-based pricing helps B2B SaaS retention. The decision is whether we move off flat pricing next quarter."
- "I have a topic: AI tools for dentists. Help me find a research question worth answering before you collect anything."
- "Use research-playbook in review mode on this deep research report. Which claims does the conclusion depend on, and do the citations support them?"
