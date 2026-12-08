# Citation check

Step 9 (rule 16). A citation can be real, from a reputable organization, and on the right subject, and still say little that supports the conclusion drawn from it. The authors of the ALCE study (EMNLP) proposed two separate measures for AI-generated citations. Use both.

- **Citation recall:** how comprehensively the claims made throughout the text are supported by the cited sources.
- **Citation precision:** how relevant and necessary each individual citation is to the specific claim it supports.

They fail independently. A report with dozens of valid citations can leave its most interesting conclusions unsupported (low recall). A report with a reference on almost every sentence can cite sources that only discuss the general subject without establishing the claim (low precision).

Contents: procedure · rating scale · running the script · what to do with the result

## Procedure

1. **List the claims.** Pull each factual claim, number, and inference out of the text. Mark the ones the argument depends on as critical.
2. **Attach citations.** For each claim, list the sources cited for it. A claim with none has no support yet.
3. **Open every critical citation.** Find the passage or table that is supposed to establish the claim. Quote it in the ledger.
4. **Rate each citation** on the scale below.
5. **Check origins.** For critical claims, note whether supporting sources share an origin (see [source-verification.md](source-verification.md)).
6. **Go to the original for critical claims.** Look at how the data was collected and whether you would interpret the finding the same way.
7. **Compute recall and precision** and list the gaps.

## Rating scale

| Rating | Meaning |
|---|---|
| `supports` | The cited material directly establishes the claim as stated. |
| `partial` | It supports part of the claim, or a weaker version. Say which part. |
| `topic_only` | Right subject and reputable source, but it does not establish this claim. |
| `contradicts` | The cited material says something different. |
| `unchecked` | Not opened or not verified. |

## Running the script

`scripts/citation_check.py` computes the numbers from a ledger. Standard library only.

```bash
python3 scripts/citation_check.py example > ledger.json   # input template
python3 scripts/citation_check.py ledger.json             # report
python3 scripts/citation_check.py ledger.json --json      # machine-readable
python3 scripts/citation_check.py ledger.json --strict    # exit 1 if any critical claim FAILs
```

What it reports:

- **Citation recall:** share of claims with at least one `supports` citation (and the share with `supports` or `partial`).
- **Citation precision:** share of checked citations rated `supports` (and `supports` or `partial`).
- **Critical claims**, each marked OK, WARN, or FAIL. FAIL: no citation rated `supports`, a citation that `contradicts`, or not verified against the original. WARN: supports rest on a single origin, no primary source among the supports, or a supporting source with no lateral read.
- Claims with no citation, citations rated `topic_only` or `contradicts`, and citations still `unchecked`.

The script counts what you rate. It does not read sources, so a wrong rating gives a wrong score. Rate from the passage, not from the title.

## What to do with the result

- **Unsupported critical claim:** find evidence, weaken the wording, or cut it. Say what the claim rested on before.
- **Low precision:** replace `topic_only` citations with the passage that establishes the claim, or remove them.
- **Single origin:** report the claim as resting on one study, with that study's limits.
- **Unverified critical claim:** open the original before delivering, or label it unverified.
- **Contradicts:** treat it as a finding. Investigate before keeping the claim.

Report recall and precision, and the claims that failed, in the report's source and citation check.
