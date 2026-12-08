# Reviewing research

Mode for checking research someone else produced: a human analyst's report, a deep research output, a model's answer, an article with statistics. The goal is to say how far the conclusion can be trusted and what to check next, not to rewrite the work.

Contents: intake · pass 1: decision and question · pass 2: method · pass 3: sources and citations · pass 4: stress tests · pass 5: communication · verdict · review format

## Intake

Get the document and anything behind it: sources, data, prompts, and the brief if one exists. Ask what decision it feeds and what the user already suspects is wrong. If the reviewed work is AI output, ask which tool and whether its sources were exposed.

## Pass 1: decision and question (rules 1–3)

- Is the decision, the decision-maker, and the time frame clear? If not, what would they have needed?
- Is the question one with a non-obvious answer, or a compiled summary?
- Did the work spend effort on the questions that matter most, or on what was easy to collect?

## Pass 2: method (rule 8)

- Were inclusion criteria, period, and metric definitions stated, and do they look fixed before the results?
- Look for choices that favor the conclusion: an odd exclusion, a convenient window, a redefined metric.
- Were changes reported with their effect?

## Pass 3: sources and citations (rules 4–7, 16)

- Pick the claims the conclusion depends on. Open the citations and rate them (see [citation-check.md](citation-check.md)).
- Trace origins: do "many sources" share one?
- Read key sources laterally. Check relevance to the specific question, not reputation.
- Compute citation recall and precision with `scripts/citation_check.py`, using the ledger you build.

## Pass 4: stress tests (rules 9–11)

- Were failures studied, or only successes?
- Were alternative explanations tried, and was the strongest counter-argument faced?
- Are the conditions where the conclusion breaks stated? If not, work out the switching values for the top assumptions yourself.

## Pass 5: communication (rules 12–14)

- Does the introduction show why the question matters?
- Does each paragraph carry claim, evidence, analysis?
- Do chart and slide titles state conclusions? Would the titles alone tell the argument?

## Verdict

| Verdict | When |
|---|---|
| Holds up | Critical claims are supported by independent, relevant sources, alternatives were tested, and the method was fixed in advance. |
| Holds with fixes | The conclusion is plausible; a few critical claims need better support or a stated limit. |
| Not yet supported | Critical claims lack independent or relevant support, or the strongest alternative was not tested. |
| Do not rely on it | Fabricated or contradicted sources, a conclusion the evidence does not reach, or a method tuned to the result. |

Choose by the weakest critical claim, not by the average quality.

## Review format

1. **Verdict** and the one-sentence reason.
2. **Critical claims table:** claim, cited source, rating, origin count, what to fix.
3. **Biggest problems** in order of effect on the conclusion, each with a quote or number from the work.
4. **Recall and precision**, and how many claims were checked out of how many.
5. **What I could not verify** and how the user could.
6. **Next steps:** the shortest list of checks that would change the verdict.

Do not guess what a source says. Mark anything you could not open as unchecked.
