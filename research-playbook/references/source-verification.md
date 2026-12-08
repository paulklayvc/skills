# Source verification

Protocol for step 5 (rules 4–7). Check a source before you invest in it, check what it is built on, then keep a record the user can audit.

Contents: orient, then go primary · lateral reading · source independence · searching both directions · source ledger

## Orient, then go primary

Starting in an unfamiliar field, secondary and tertiary sources (industry reports, articles, summaries) are the fastest way to learn the terminology and the main arguments. Use them for that. Once the questions get specific, answer them from primary sources: original research, raw data, financial statements, interviews with people who have firsthand knowledge.

Relevance beats reputation. A report from a highly respected organization can be a poor source for your question if its researchers had no access to the relevant data or designed the method to study something else. Before relying on a finding, ask:

- How did they arrive at it?
- Did the information they had allow the conclusion you want to draw?
- Was the method built for this question or an adjacent one?

## Lateral reading

Fact-checkers evaluate an unfamiliar source by leaving it. In the Stanford study the article cites, historians with PhDs and Stanford students spent their time on the site's content and design; the fact-checkers opened other tabs and were faster and more accurate. Do the same before reading closely:

1. Open a new search; do not stay on the page.
2. Who is behind the organization or author? Who funds it?
3. What do independent sources say about it, and what do they say about the specific claim?
4. What interest might it have in this conclusion?
5. How is it regarded in the relevant field?
6. Decide: study it, use it with a caveat, or drop it. Record the decision and the reason in the ledger.

Professional-looking sites, reports, and articles are cheap to produce with AI, so polish carries no weight as evidence.

## Source independence

Count origins, not sources. If ten publications give the same statistic, follow their references. If all ten trace back to one study, your confidence depends on that study.

1. For each source supporting a key claim, find where its data came from: its own survey, a named dataset, another publication, a press release.
2. Give sources with the same underlying data the same origin ID in the ledger.
3. Count distinct origins per claim. One origin means the claim is as strong as that study, however many sources repeat it.
4. Prefer two studies by different researchers on different datasets over any number of repeats.
5. When an AI tool lists many supporting publications, assume nothing about independence; trace them yourself.

## Searching both directions

Once you find a strong study, use it as an anchor.

- **Backward:** go through its references for the foundational research and the original data behind its findings.
- **Forward:** find recent publications that cite it, to see whether its conclusions were confirmed, refined, or challenged.

Together they show where an assumption came from, which findings held up, and where researchers still disagree. A few high-quality anchors go a long way.

## Source ledger

Keep one row per source as you work. [scripts/citation_check.py](../scripts/citation_check.py) reads the same fields.

| ID | Source | Type | Origin ID | Lateral read | Fits the question? | Notes |
|---|---|---|---|---|---|---|
| S1 | Title, author, date, link | primary / secondary / tertiary | the underlying study or dataset | yes / no / partial | yes / partly / no | what it can and cannot support |

- **Type:** primary means original data, research, filings, or a firsthand account.
- **Origin ID:** the same ID for every source that rests on the same data.
- **Lateral read:** whether you checked who is behind it and what others say. A "no" on a source behind a critical claim is a gap to close.
- **Fits the question:** whether the method and data support this question, not a nearby one.
