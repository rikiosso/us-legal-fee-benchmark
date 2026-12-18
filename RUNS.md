# Benchmark experiment log

[Project overview](README.md) · [Comparison rules](docs/rules.md)

Each entry records the question, source population, selection rules, checks, cost and decision. For future runs, write the plan before spending, replay the routing on saved examples, then reconcile the results against the request ledger. Record failed experiments and changes alongside successful ones.

## 18 December 2026 · All legal services and markets

**In progress.** Which published fees can we recover from the same 21,519 pages if we keep the service and location as attributes? The source collection still reflects a California search. This is a broader reading of existing pages across 7,681 domains, with no new crawl.

### What changes

1. **Collect broadly.** Luna 6 reads 9,489 batches across all practice areas. Retain the original service, scope, pricing basis, amount, quote and source. Preserve bundles and tiers. Keep the office and the market separate. Missing location no longer discards a fee.
2. **Check the evidence.** Python requires a paid service or product with a positive currency amount inside the price and the quoted passage. The passage must match the supplied text and text recovered from the saved original after whitespace normalization. Keep free offers, percentage-only terms and ambiguous amounts separately.
3. **Verify only a price Luna identified.** Sol 6.2 gets an ID, the amount and its surrounding excerpt. It checks what the amount buys without seeing Luna’s classification. An empty or incomplete response alone can never trigger verification. There is no negative sample in this run.
4. **Count observations before comparisons.** Keep earlier readings separate in the same database. Check for duplicates and distinguish agreement on a paid amount from agreement on the service and price wording. Provider identity, scope and market still need review before comparison.

### Pilot and controls

The initial ten batches produced qualifying amounts in one batch. Five additional batches with previously observed prices expanded the pilot. Sol received three source-backed amounts in one request. The pilot cost about $0.02. A dense page reached the output limit, so truncated responses get one recovery pass in smaller sections.

The $25 ceiling covers both models, the pilot and retries. Each request reserves its maximum estimated cost before dispatch. The final audit reconciles Sol requests with individual Luna records. This design measures what passes the checks. It does not measure missed offers.

## 18 December 2026 · California · Beyond the first five services

**Question.** How much business legal pricing can we recover from pages already collected if we remove the five-service limit?

**Result.** Two independent readings agreed on 378 candidate records across 113 domains with matching price evidence and a cited passage for the market. A passage can mention California without establishing that a fee applies there. These records still need review for geography, provider, scope and duplicates. No benchmark prices were released.

### Search and extraction

We reused 21,519 saved pages from 7,681 domains, including development examples. No new web search or crawl took place. This sample cannot estimate how often California firms publish prices.

1. Group text by domain into 9,489 batches of up to five fragments. Split long pages with overlap.
2. Ask Luna 6 for every explicitly priced business legal service. Preserve the wording, unit, scope, terms, source and market evidence. Keep bundle prices intact and record alternatives and tiers separately where priced separately.
3. Give Sol 6.2 the same source text and instructions without Luna’s answers. Both readers return structured data with a 4,096-token output limit.
4. Match by page, normalized service label and price text. Check the quoted passages against the exact fragments each reader received.

| Stage | Count |
|---|---:|
| Luna batches with at least one offer | 1,211 |
| Raw Luna rows, including free offers | 2,537 |
| Raw Sol rows after continuation | 1,870 |
| Distinct matches on page, service and price | 881 |
| Both price quotes found in source with the numeric price text | 841 |
| Both readers tagged California or a market including it and supplied matching source passages | 378 |

Exact matching can miss synonymous labels. One offer can appear on several pages. Domains are not a count of distinct firms.

### Where the verification budget went

The intended rule was to check flagged offers. The first implementation also sent batches marked incomplete, including invalid responses. A reader could mark a source incomplete even when it found no offer. The queue followed batch order and gave those cases equal priority.

| Original pass | Batches | Estimated API cost |
|---|---:|---:|
| Luna extraction | 9,489 | $5.31 |
| Sol checks with Luna offers | 755 | $12.41 |
| Sol checks without Luna offers | 2,041 | $21.52 |

Of the 2,041 checks, 2,010 followed empty incomplete responses and 31 followed invalid responses. Sol returned candidates in 26 of those batches. The planned random negative sample never ran. These checks cannot measure the overall miss rate.

The initial pass stopped at $39.24 when the next reservation would exceed the $40 limit. Luna had 32 invalid responses and Sol had 28. Of 511 rows in 456 unchecked batches, 468 used free or similar wording. Another 71 rows lacked a valid second response.

### Correction and replay

A first correction required a nonzero digit. Two additional checks covered payment surcharges and contingency wording. Neither added a paired California candidate. A free 30-minute consultation also passes a digit test, so that test was retired.

The automatic queue now requires a Luna offer with a positive dollar amount in its quoted price, a California or multistate California label and a market passage. Empty and invalid responses stay out. Preserve percentages, ambiguous currencies, free offers and uncertain geography separately. Any negative audit needs its own sampling plan and budget.

Replaying the rule on all 9,489 batches selected 234. One previously unchecked offer advertised general defense from $250 without tying the price to business work. We held it for review. All 233 remaining batches had already received a Sol attempt. Failed attempts still need separate review.

**Final cost estimate.** $39.27 of $40 based on the local request ledger at uncached rates. The two additional checks cost $0.0323 combined. This is an extraction experiment. Publication requires a separate review of scope, applicability and duplicate offers.
