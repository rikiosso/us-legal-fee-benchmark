# Benchmark experiment log

[Project overview](README.md) · [Comparison rules](docs/rules.md)

Each entry records the question, source population, selection rules, checks, cost and decision. For future runs, write the plan before spending, replay the routing on saved examples, then reconcile the results against the request ledger. Record failed experiments and changes alongside successful ones.

## 18 December 2026 · All legal services and markets

**Result.** Sol found evidence of a paid offer for 2,344 amounts across 400 domains. On 684 records across 153 domains, both models also agreed on the service label, price wording and whether the offer was a service or a product. Those 684 include 670 services and 14 products. The estimated API cost was **$13.71 of $25**.

**Question.** What do we recover when we keep fees from every practice area and record location separately? We reused 21,519 saved pages from 7,681 domains. The original search focused on California. We made no new crawl and cannot infer national coverage.

### How the checks worked

1. **Extract.** Luna 6 read the saved text for each provider’s own offers. It kept ranges, tiers, bundles, billing units and conditions with the original wording and URL. We recorded office location separately from the market a fee applies to. An unknown market no longer excluded a fee.
2. **Check the source.** Python required a positive currency amount within a quoted price. The passage had to appear both in Luna’s input and in text recovered from the saved page after normalizing whitespace. We skipped repeated combinations of domain, service, price, passage, type and billing basis.
3. **Verify.** Sol 6.2 received up to five excerpts per request, each with an ID and the exact amount to check. It saw no service labels from Luna. To count, Sol had to identify a paid offer and return that amount in a price and a verbatim passage from the excerpt. For a range, agreement on one amount alone does not confirm both endpoints.

| Stage | Records |
|---|---:|
| Luna observations saved | 12,518 |
| Marked as paid services or products | 3,924 |
| Passed the source checks | 3,105 |
| Sent to Sol after removing 99 repeats | 3,006 |
| Supported by a second passage check | 2,344 |
| Also matched on label, price text and type | 684 |

We retained 6,560 free offers, 692 percentage terms and 1,342 other observations separately. Of the paid records, 819 failed the first checks. Sol held 432 for review and rejected 183. Another 42 failed the evidence checks. One reply repeated an ID, so we set aside all five items in that batch.

### What the broader search added

Of the 400 domains with supported amounts, 305 were absent from the previous California business fee shortlist. Both the scope and the verification method changed. The two runs overlap and their totals cannot be added.

In 1,051 of the 1,660 records that fell short of a full wording match, the models agreed on price text and offer type but used different service labels. The next step is to review these labels against the quoted scope, then check provider identity, duplicates and market before comparing fees. No benchmark prices were released.

### Pilot, coverage and cost

The first ten batches yielded one batch with qualifying prices. We added five batches containing previously observed prices. Sol checked three amounts in one pilot request. The pilot cost about $0.02 and is included in the total.

Of 9,489 planned batches, one reused an identical input and 28 reached the output limit. Luna returned usable results for 98 of 99 smaller sections on the recovery pass. One page remained partially covered. Luna flagged 954 responses as potentially incomplete.

**Routing audit.** We reconstructed every request from the saved inputs and compared its hash with the request log. All 602 Sol batches and one retry traced back to a specific paid amount from Luna for every item. **Zero** checks came from the 4,169 empty Luna responses, including 498 flagged incomplete. We did not sample negatives, so this run cannot estimate how many offers Luna missed.

**Cost.** The ledger reserved the maximum estimated cost before each request. It recorded $6.397 for Luna and $7.318 for Sol at uncached rates, including full reservations for ten attempts with no usage report. The total uses unrounded values.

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
