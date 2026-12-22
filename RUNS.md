# Benchmark experiment log

[Project overview](README.md) · [Comparison rules](docs/rules.md)

Each entry records the question, source population, selection rules, checks, cost and decision. For future runs, write the plan before spending, replay the routing on saved examples, then reconcile the results against the request ledger. Record failed experiments and changes alongside successful ones.

<!-- begin finish22 -->
## 22 December 2026 · Final 3,030 queued pages

**Finished with exceptions at 2026-12-22 16:32:57 UTC.** Can we recover additional distinct fees from the 3,030 untouched pages left in the 9,843-page pass below? The 753 partial reviews stay separate. Other saved pages supply context only. No new crawling.

1. Reopen saved evidence and check its hash. Terra reads the page. Code checks the amount and verbatim quote before Sol verifies a candidate. A supported observation may still be a product or a repeated fee.
2. In phase 3, Luna classifies paid legal work and checks the market. Sol checks qualifying records. Require agreement on billing basis and documented state coverage. Distinguish direct fee evidence from explicit service territory. Audit scope, terms and possible repeats within this batch and against the 5,557 previously accepted fees. These are automated decisions.
3. Before starting, replay eight pages, reproduce the 5,557 prior IDs offline and test concurrent budget reservations across restarts. Start with three live page workers before scaling to 24. Keep partial reviews separate from complete ones.

The run uses overlapping sections on price-dense pages and holds candidates with incomplete quotes. Concurrency drops as remaining extraction funds fall. Phase 3 runs alongside extraction and checks the final batch after extraction closes.

| Saved page status | Count |
|---|---:|
| Completed without flagged issues | 2,700 |
| Partial review | 330 |
| In progress | 0 |
| Queued | 0 |
| Failed or deferred | 0 |

Processed pages yielded 4,603 candidates sent to Sol and 4,219 supported observations. The latest completed phase 3 pass covered 3,844 new service observations and added **297 distinct fees**. The combined total is 5,854 across 1,888 domains. Of these fees, 2,117 have direct state evidence and 3,737 rely on service territory alone. State counts may overlap.

**Separate $45 API cap.** Estimated charges including pending reservations and uncertain calls total $37.0019, with $34.1269 against $38.25 for extraction and $2.8750 against $6.75 for phase 3. Successful calls alone account for $36.8072. Retries count against the same limits. Unfinished work remains saved.
<!-- end finish22 -->

<!-- begin day22 -->
## 22 December 2026 · Remaining saved pages

**Stopped at 2026-12-22 12:45:03 UTC.** This pass covers only the 9,843 currency pages left from the nationwide crawl below. It includes 9,810 untouched pages, 32 failed pages and one deferred page. No new crawling. Other saved pages supply context only.

1. Reopen saved evidence and check its hash. Terra reads the page. Code checks the amount and verbatim quote before Sol verifies a candidate. A supported observation may still be a product or a repeated fee.
2. In phase 3, Luna classifies paid legal work and checks the market. Sol checks qualifying records. Require agreement on billing basis and documented state coverage. Distinguish direct fee evidence from explicit service territory. Audit scope, terms and possible repeats within this batch and against the 4,692 previously accepted fees. These are automated decisions.
3. Before starting, replay eight pages, reproduce the 4,692 prior IDs offline and test concurrent budget reservations across restarts. Start with three live page workers before scaling to 24. Keep partial reviews separate from complete ones.

The first three retries hit the 4,096-token output limit. We paused the pilot, retained its costs and added overlapping sections for pages with more than 20 dollar amounts per window. We checked full text coverage on 45 saved pages. The revised pilot starts with previously untouched pages. Quotes still have to match the saved source. The first restart exposed separate proof caches for extraction and verification. The guard deferred those pages before sending them to Sol. We aligned the caches, tested valid and altered excerpts and resumed with the same spending ledgers. Earlier pilot charges are checked against their original evidence. Reprocessed pilot results replace the provisional counts.

At the next pause, 721 pages had full or partial results. One section cut through a five-digit amount. The full excerpt check blocked the shortened amount before verification. We changed the handling to isolate that candidate, replayed the saved evidence and resumed the same ledgers. The 255 additions at that checkpoint are included in the cumulative results below.

| Saved page status | Count |
|---|---:|
| Completed without flagged issues | 6,060 |
| Partial review | 753 |
| In progress | 0 |
| Queued | 3,030 |
| Failed or deferred | 0 |

Processed pages yielded 12,569 candidates sent to Sol and 11,496 supported observations. The latest completed phase 3 pass covered 10,240 new service observations and added **865 distinct fees**. The combined total is 5,557 across 1,793 domains. Of these fees, 2,043 have direct state evidence and 3,514 rely on service territory alone. State counts may overlap.

**Separate $100 API cap.** Estimated charges including pending reservations and uncertain calls total $91.3466, with $82.5996 against $85 for extraction and $8.7470 against $15 for phase 3. Successful calls alone account for $91.1331. Retries count against the same limits. Unfinished work remains saved.
<!-- end day22 -->

<!-- begin night22 -->
## 22 December 2026 · Nationwide crawl with a price filter

**Stopped at 06:58:51 UTC.** Of 82,149 remaining Overture domains, 41,529 yielded saved pages, 0 are active and 0 remain queued. The rest include unreachable sites, access restrictions and sites without usable pages.

1. Check the shared domain and URL register before fetching. Respect access restrictions and save up to five pages per domain with hashes. The five-site pilot replayed saved evidence. After a local file limit interrupted startup, we closed database connections promptly and returned 59,105 unclaimed entries to the queue.
2. Send pages with currency expressions to Terra, plus a deterministic 1% sample of other pages to check for misses. Python checks each positive amount and quotation against the page before Sol sees it. Counts below include partial reviews with issues and can include products and repeats.
3. Recheck paid services against saved text. Luna and Sol must agree on the billing basis and support the same state with quotations. Separate direct evidence from service territory. Check for repeated offers against the previous 3,492 and within this run. Keep unresolved cases out of the total.

| Page group | Saved | Processed | Candidates sent to Sol | Supported observations |
|---|---:|---:|---:|---:|
| Currency expression | 18,870 | 9,027 | 6,371 | 5,949 |
| Other pages, sample only processed | 92,301 | 427 | 1 | 1 |

**Latest completed reconciliation** covered 5,624 new service observations. It added 1,200 distinct fees for a combined 4,692 across 1,579 domains. 1,760 have direct evidence for at least one state. This is an automated sample of advertised fees.

**API cost controls.** Successful calls account for an estimated $82.887 in extraction and $9.054 in reconciliation. Including outstanding reservations and uncertain charges, the ledger counts $92.834 against the $100 limit ($85 extraction and $15 reconciliation). The window ends at 08:00 UTC. Unprocessed pages remain available for later review.
<!-- end night22 -->

<!-- begin states22 -->
## 22 December 2026 · Nationwide reconciliation using firm-wide evidence

**3,492 distinct advertised fees across 1,175 domains.** This includes 2,008 previously accepted offers and 1,484 additions. Of the combined total, 1,295 have direct evidence for at least one state. The others rely on explicit service coverage. A fee can apply to more than one state, so 3,772 state assignments exceed the national count. This is an automated sample of advertised offers. It does not establish market rates.

We checked 8,196 pending observations. The 26 provisional additions described below were outside this batch and are excluded from this total. The three amounts in pounds sterling failed the US dollar check. We reused the December 19 method with 10,676 saved pages across 1,283 domains. We kept the earlier 2,008 accepted decisions and their source versions for comparison.

| Review stage | Records |
|---|---:|
| Luna first review | 8,193 |
| Independent Sol review | 3,230 |
| Sol scope, geography and duplicate audit | 2,596 |
| New distinct accepted fees | 1,484 |

Both readers had to cite saved text supporting the same market and agree on the fee basis. We grouped matching amounts by provider and checked for repeated descriptions, preserving different services, units, terms and tiers. A separate pass compared surviving same-price offers. Of the observations marked repeat, 205 point directly to a previously accepted ID. We checked citations, baseline records, state totals and the request ledger locally. No fresh crawling or human validation.

The shared USD 20 ceiling covered the pilot and retries. Recorded charges and reservations were USD 14.05. The separate extraction cost appears below.

### Cost comparison for extraction

Using the same cache adjustments on returned usage, December 19 cost an estimated USD 40.04 and December 21–22 cost USD 189.54. Earlier ledger figures include different treatment of writes and outstanding reservations. These are estimates, not invoices.

| Estimated USD | December 19 | December 21–22 |
|---|---:|---:|
| First read | 24.56 (Luna) | 168.09 (Terra) |
| Sol verification | 15.48 | 21.45 |

Terra had ten times Luna’s ordinary token rates. The later run read individual pages instead of grouping them by website. It used fewer total first-pass tokens, though it made more calls. Applying Luna rates to exactly the same Terra usage while holding Sol constant gives USD 38.26. This isolates the effect of pricing. A real switch could change usage and accuracy.

Pages without a detected monetary signal consumed USD 64.13 within the later run and returned no supported price. Test for missed offers on an independent sample before skipping such pages.

### Decisions for the new batch

| Outcome | Observations |
|---|---:|
| no verified first market or terms | 2,935 |
| retain | 1,484 |
| repeat | 943 |
| other | 863 |
| uncertain | 511 |
| support | 490 |
| second review held | 436 |
| terms held | 198 |
| bundle | 152 |
| scope | 47 |
| terms | 44 |
| amount | 27 |
| product | 23 |
| market | 22 |
| provider | 13 |
| uncertain repeat | 4 |
| source | 3 |
| identical | 1 |

### Combined state counts

| State | Fees | Direct | Coverage | Domains |
|---|---:|---:|---:|---:|
| CA | 731 | 204 | 527 | 248 |
| TX | 403 | 197 | 206 | 123 |
| FL | 377 | 132 | 245 | 119 |
| NY | 242 | 83 | 159 | 61 |
| NC | 128 | 19 | 109 | 40 |
| IL | 120 | 44 | 76 | 39 |
| TN | 115 | 51 | 64 | 26 |
| GA | 105 | 40 | 65 | 46 |
| NJ | 89 | 22 | 67 | 28 |
| WA | 85 | 34 | 51 | 40 |
| MT | 83 | 22 | 61 | 7 |
| VA | 76 | 35 | 41 | 32 |
| PA | 72 | 8 | 64 | 29 |
| MO | 71 | 44 | 27 | 25 |
| AZ | 63 | 28 | 35 | 22 |
| CO | 62 | 16 | 46 | 24 |
| MI | 58 | 16 | 42 | 20 |
| NV | 56 | 37 | 19 | 14 |
| AL | 49 | 26 | 23 | 19 |
| MA | 49 | 21 | 28 | 16 |
| OR | 47 | 24 | 23 | 17 |
| UT | 44 | 18 | 26 | 23 |
| MD | 39 | 21 | 18 | 22 |
| MN | 39 | 6 | 33 | 13 |
| SC | 39 | 20 | 19 | 15 |
| ID | 37 | 2 | 35 | 13 |
| OK | 37 | 8 | 29 | 15 |
| OH | 36 | 12 | 24 | 17 |
| LA | 34 | 11 | 23 | 15 |
| IA | 33 | 3 | 30 | 12 |
| NM | 33 | 8 | 25 | 13 |
| KY | 32 | 26 | 6 | 11 |
| CT | 25 | 14 | 11 | 13 |
| KS | 24 | 14 | 10 | 4 |
| WV | 24 | 6 | 18 | 5 |
| WY | 22 | 15 | 7 | 8 |
| DC | 21 | 5 | 16 | 9 |
| ND | 21 | 1 | 20 | 4 |
| WI | 21 | 7 | 14 | 14 |
| ME | 20 | 3 | 17 | 7 |
| DE | 18 | 13 | 5 | 13 |
| MS | 16 | 7 | 9 | 10 |
| IN | 15 | 8 | 7 | 12 |
| VT | 15 | 11 | 4 | 4 |
| NE | 12 | 5 | 7 | 6 |
| RI | 9 | 6 | 3 | 4 |
| HI | 8 | 6 | 2 | 5 |
| AK | 6 | 1 | 5 | 3 |
| NH | 6 | 1 | 5 | 4 |
| AR | 4 | 1 | 3 | 4 |
| SD | 1 | 0 | 1 | 1 |
<!-- end states22 -->

<!-- begin overnight21 -->
## 22 December 2026 · How many distinct fees can we count?

**2,008 fees passed the earlier nationwide review.** The latest screening identified 26 provisional additions. The remaining 8,196 service observations include repeats and unresolved offers. The all-run total is still open.

The December 19 review combined 8,448 earlier records and 6,136 nationwide observations. Of the 2,008 retained fees, 910 came from nationwide records and 1,098 from earlier records. These are source assignments after reconciliation. The previous classification used other pages on each site to check where the fee applied. In 837 accepted offers, at least one reviewer cited another page for geography.

The December 22 local screen required a single matching state name in the price quotation, market label and market evidence. It also held same-domain amount collisions. Of the earlier 2,008 accepted offers, just 126 had exactly one recognized full state name in the saved price quotation that matched an accepted state. This diagnostic tests only the quotation condition. It shows why the shortlist cannot measure the new collection's yield. No additional API spending.

**Decision.** Repeat the site-level review using saved evidence, compare candidate duplicates with the earlier inventory and audit a sample. Preserve distinct scopes, tiers, units and terms. Record direct and coverage evidence separately. Keep unresolved cases outside the accepted total.

## 22 December 2026 · Repeated work and budget controls

The new shared register checks domains, map requests and page addresses before retrieval. The initial comparison found zero previously attempted domains among 82,149 fresh leads still queued. Different pages may repeat an offer. That requires a separate comparison after extraction.

The overnight runner now protects 15% of a fresh budget for review. Offline tests covered eight parallel workers and a restart. The new limit has yet to run on a paid job. Both changes followed the collection below.

## 21–22 December 2026 · Nationwide extraction

**39,231 distinct URLs processed.** Terra 6.1 read individual pages. Sol 6.2 checked 9,567 candidate amounts backed by source passages. The result was 8,222 service observations and 868 product observations across 1,312 domains. No final geographic or duplicate review is implied.

The crawler followed previously unvisited Overture leads and additional links on known sites. Firecrawl Map supplied URLs. The crawler checked access rules and retained source bytes. We prioritized monetary text and expanded from 16 to 32 concurrent readers. After an interruption the workers resumed against the same ledgers. The budget guard stopped the run before the time limit.

The earlier Firecrawl sample contributed 7,757 queued URLs. We saved 5,441 pages, skipped 115, stopped on 7 and recorded 56 duplicates. Another 2,138 URLs were held after access or protocol failures. These figures describe a subset of the work. The initial USD 3 allocation is included below.

| Measure | Result |
|---|---:|
| Estimated completed API usage | USD 189.54 |
| Conservative ledger total including reservations | USD 199.30 |
| Approved limit | USD 200 |
| Saved pages awaiting extraction | 28,871 |
| Of those, pages with a monetary signal | 16 |

Among 22,182 successfully processed pages without that signal, the pipeline supported 0 observations. This does not establish recall. Sample the remaining pages independently before deciding whether to process all of them.

## 21 December 2026 · Model comparison on saved examples

Twenty development pages covered 54 labelled offers across five services. Each pair handled the five negative pages correctly. The test reused familiar examples and cannot establish nationwide accuracy.

| First reader and verifier | Service and amount | All fields and evidence | Exact pages | Standalone USD |
|---|---:|---:|---:|---:|
| Luna and Sol | 50/54 | 48/54 | 17/20 | 0.315 |
| Luna and Terra | 51/54 | 41/54 | 18/20 | 0.126 |
| Terra and Sol | 53/54 | 52/54 | 19/20 | 0.414 |
| Terra and Luna | 53/54 | 45/54 | 19/20 | 0.128 |

Shared first reads brought total test usage to an estimated USD 0.85, separate from the overnight budget. Terra recovered two specialist review fees Luna missed. Both first readers found a fee that a table-formatting check rejected. The reported scores retain that failure. We chose Terra and Sol for the broader test.

## 18 December 2026 · Firecrawl Map pilot

We selected 50 California Foursquare domains with business-law signals and limited prior coverage. Map returned 48 maps for 50 credits. Forty domains yielded 7,766 previously unseen paths. The initial screen captured 25 additional pages, nine through Map. It found no new comparable California fees for the original five services. The broader follow-up excluded nine paths already in the saved inventory. A discovered URL alone says little about price coverage.
<!-- end overnight21 -->

## 19 December 2026 · Distinct legal fees by state across all collections

**2,008 distinct advertised legal fees across 707 websites passed automated review.** Of these, 739 had direct evidence for at least one state. The remaining 1,269 relied on explicit service coverage. These counts describe the saved sample. They do not measure how often firms publish prices or establish comparable market rates.

A direct link ties the offer, fee schedule or specific work to the state or an unambiguous locality. Coverage means the firm explicitly serves that area and the service fits. A listing, office, licence or generic nationwide claim alone did not qualify. Where reviewers differed on the strength of the link, we used coverage. 124 offers qualified in multiple jurisdictions, giving 2,175 state assignments. Each counts once nationally. Zero means no qualifying record in this review.

| State | Fees | Direct | Coverage | Websites |
|---|---:|---:|---:|---:|
| CA | 728 | 203 | 525 | 245 |
| TX | 102 | 62 | 40 | 38 |
| NC | 88 | 14 | 74 | 30 |
| FL | 76 | 34 | 42 | 28 |
| MT | 74 | 21 | 53 | 6 |
| NY | 63 | 28 | 35 | 16 |
| TN | 61 | 19 | 42 | 15 |
| WA | 56 | 24 | 32 | 22 |
| MO | 52 | 34 | 18 | 15 |
| AZ | 45 | 18 | 27 | 15 |
| IL | 40 | 13 | 27 | 14 |
| NV | 40 | 30 | 10 | 12 |
| VA | 35 | 18 | 17 | 15 |
| PA | 34 | 2 | 32 | 12 |
| UT | 34 | 15 | 19 | 19 |
| NM | 33 | 8 | 25 | 13 |
| AL | 32 | 19 | 13 | 15 |
| ID | 32 | 1 | 31 | 12 |
| MN | 31 | 3 | 28 | 9 |
| OR | 31 | 21 | 10 | 14 |
| CO | 29 | 6 | 23 | 9 |
| OK | 29 | 6 | 23 | 10 |
| KY | 28 | 25 | 3 | 9 |
| IA | 24 | 3 | 21 | 10 |
| KS | 24 | 14 | 10 | 4 |
| GA | 23 | 11 | 12 | 14 |
| SC | 23 | 16 | 7 | 9 |
| MD | 21 | 14 | 7 | 12 |
| MI | 21 | 4 | 17 | 7 |
| ND | 21 | 1 | 20 | 4 |
| NJ | 21 | 6 | 15 | 7 |
| WV | 20 | 2 | 18 | 5 |
| CT | 19 | 10 | 9 | 9 |
| LA | 17 | 5 | 12 | 9 |
| OH | 17 | 6 | 11 | 9 |
| MS | 16 | 7 | 9 | 10 |
| WI | 16 | 7 | 9 | 12 |
| DE | 15 | 10 | 5 | 11 |
| MA | 15 | 10 | 5 | 7 |
| VT | 15 | 11 | 4 | 4 |
| ME | 14 | 3 | 11 | 7 |
| IN | 10 | 7 | 3 | 8 |
| WY | 9 | 2 | 7 | 7 |
| HI | 8 | 6 | 2 | 5 |
| NE | 7 | 4 | 3 | 5 |
| AK | 6 | 1 | 5 | 3 |
| DC | 6 | 1 | 5 | 4 |
| RI | 6 | 3 | 3 | 3 |
| NH | 4 | 1 | 3 | 3 |
| AR | 3 | 1 | 2 | 3 |
| SD | 1 | 0 | 1 | 1 |

### How we counted

We combined 8,448 prior records, already including the original preview, with 6,136 overnight observations. We held 362 for source, quotation or amount issues. Luna 6 classified 14,222 records. Early batches with invalid responses were set aside and retried with a required field for each row. Sol 6.2 independently read 3,474 priced candidates backed by matched passages. Both readings had to support the same jurisdiction and compatible terms.

Sol then audited 2,729 candidates grouped by website, provider aliases and amount. A further Sol pass checked 575 surviving records that shared a provider group and amount with another record, including repeats spanning different batches. We excluded 436 identified repeats and held the rest that failed the final checks. We kept distinct services, units and tiers. An intact range or an offer with alternatives counts once. Unrelated bundles, products, nonlawyer services and unresolved cases stay outside the totals. We kept the source links, excerpts and decisions privately.

The California count replaces the earlier California-only estimate for this snapshot. We reran the review across all markets using different excerpts and stricter agreement on fee terms. Changes reflect both new evidence and reclassification. These are automated decisions before human sampling. Missed aliases, ambiguous terms and incomplete pages can affect the result.

Estimated additional API cost was **USD 13.89** including pilot calls and failed attempts under a USD 25 ceiling. No fresh crawling.

## 19 December 2026 · Nationwide collection

**36,907 distinct websites processed across 51 listing jurisdictions.** We saved 78,816 pages from 20,676 websites. Completed reviews covered 6,720 candidate amounts. Sol supported 6,136 observations, including 5,653 where both readings identified paid services. These are observations before cross-run deduplication and market verification. We held 2 unfinished or failed jobs separately.

We rotated public Overture leads across states, revisited California websites and followed unused links. Previously registered domains and protected evaluation records were excluded from fresh discovery. The crawler checked access rules and saved source bytes. Luna 6 extracted offers. Sol 6.2 received only positive amounts with a matching price and source passage. We kept products separate and assigned no fee market from a listing alone.

The estimated cost including pilots, retries and outstanding reservations was USD 37.0598 within a shared USD 100 limit. Final worker status was time reached. No individual prices were published.

## 19 December 2026 · California fees across saved collections

**595 distinct advertised offers across 198 websites passed the automated review.** For 265, the offer, service or fee page directly linked the work to California. For 330, the firm expressly served a California market and we found no conflicting restriction. Use the first group for the stricter geographic definition. An office address alone did not qualify.

| Pricing basis | Offers |
|---|---:|
| Fixed | 431 |
| Starting price | 81 |
| Hourly | 48 |
| Range | 21 |
| Recurring | 14 |

We reviewed 8,448 records from 1,246 domains. These comprised 3,625 previously reconciled groups including the national preview, 125 observations from the California and North Carolina follow-up and 4,698 observations from the California Overture passes. The original 1,361 preview offers are already represented in the earlier groups. We used saved pages and kept evaluation examples separate.

We matched quotations and dollar amounts against saved text. We held 54 records at this step. Luna 6 returned usable classifications for 8,385 records. Nine repeated inputs remained unresolved after individual retries. In the five-site pilot, a California tax reference had been mistaken for evidence of a fee market. We tightened the rule before scaling.

Sol 6.2 independently reviewed 999 priced candidates with matching geographic passages. Of these, 840 passed to a further Sol review grouped by domain, provider name and amount. We excluded 91 repeats and held three more possible repeats. We kept different tiers, terms and services separate. A range counts once. A package does not establish prices for its components.

The estimated incremental API cost was **USD 3.97** including tests and retries. The ledger includes USD 0.011 for 22 attempts without a validated result. These are automated inventory decisions. Provider aliases and service boundaries may still affect the count. The offers cover different services and billing terms and cannot be pooled into a statewide median.

## 18 December 2026 · California coverage and API expense

**Estimated API cost for the run was USD 19.24.** Luna 6 used USD 6.517 across 12,364 requests. Sol 6.2 used USD 12.719 across 1,095. The 17 batches finished in 107 minutes under one USD 25 ceiling. The estimate includes pilots and retries. Recorded token usage accounts for USD 19.219 and we included USD 0.017 for four requests with unconfirmed usage.

**442 additional sites published amounts we could substantiate**, bringing the California Overture total from 147 to 589. We processed 9,927 distinct hosts and saved 24,508 pages from 5,892 of them. Of 4,028 supported observations on 488 sites, both models identified 3,069 paid services and 812 products. They differed on type for 147 rows.

The models also agreed on the service label and exact price wording for **1,074 service observations across 219 sites**. We kept those separate from reconciled offers. Repeat listings, provider identity and the market where each fee applies still need review. One forms catalogue alone supplied 509 product observations in the fee and booking pass.

| Group | Hosts processed | Pages saved | Prices checked | Amounts supported | Close matches including products | Sites with support |
|---|---:|---:|---:|---:|---:|---:|
| Unknown status | 1,311 | 1,523 | 229 | 190 | 70 | 43 |
| Broader category, legal name | 1,923 | 1,962 | 149 | 106 | 47 | 29 |
| Other screened legal services | 4,592 | 4,910 | 2,276 | 1,698 | 559 | 233 |
| Deeper follow-up | 5,744 | 12,329 | 1,132 | 890 | 302 | 228 |
| Remaining fee and booking links | 465 | 607 | 1,142 | 838 | 218 | 47 |
| Service and FAQ links | 1,379 | 2,855 | 209 | 165 | 52 | 58 |
| Sitemap links | 1,534 | 322 | 176 | 141 | 59 | 17 |

**What deeper crawling added.** The first three groups yielded 8,395 pages on 4,042 of 7,826 new sites. They produced supported prices on 305 sites. Following links on new and previous sites added 95 sites with their first supported price. The targeted passes added 12 from fee and booking links, 21 from service and FAQ links and 9 from sitemaps. The last four rows revisit earlier sites. One malformed URL interrupted a follow-up visit, excluded from the table.

The first group covers Overture attorney or law firm listings with unknown operating status. Across all passes these 1,311 sites produced 343 supported observations on 65 sites, up from 190 on 43. We saved pages on 715 of the 1,311. Both models classified 315 observations on 64 of these sites as paid services. We also screened 8,960 broader legal-service leads, setting aside 1,220 ambiguous listings, 1,047 with activity concerns and 178 possible aliases. We prioritised open listings with names suggesting legal work. 5,147 California Overture hosts remain outside the register, including held listings.

**Checks.** We respected robots rules, paced public HTTPS requests and saved up to three pages per visit. We used earlier captures to find new links and exclude repeated text. Luna received 24,508 pages after HTML checks. It flagged 947 readings as potentially incomplete. We lacked full response coverage on 4 pages.

Sol received only IDs, positive amounts and excerpts for paid offers Luna found in the source. Sol checked 5,313 candidates. We reconstructed all 1,095 Sol requests against the ledger. None were empty. We repeated 15 item checks after 3 responses failed to match the requested IDs. One batch paused on repeated text. We verified the page IDs and identical passages at different positions before reusing the readings.

## 18 December 2026 · California leads missed by the firm name filter

**71 additional websites showed evidence of paid offers.** Across both California Overture groups and the deeper follow-up, 147 of 5,284 websites have at least one supported amount. The 670 observations can include repeats and products. Firm identity, service scope and the market where a fee applies still need verification.

### Selection and results

We tested whether the original name filter missed providers. Overture listed these 2,186 sites under open California attorney or law firm locations. Their business names did not match the original legal-name patterns. We checked every host against the register and kept these leads separate from the first 3,098. A directory label alone cannot establish who operates a site.

| Stage | Result |
|---|---:|
| Hosts with saved pages | 1,253 of 2,186 |
| Pages saved | 2,594 |
| Pages read by Luna 6 after evidence checks | 2,592 |
| Paid rows identified by Luna | 761 |
| Source-backed candidates sent to Sol 6.2 | 630 across 73 hosts |
| Amounts supported by the second reading | 495 across 71 hosts |
| Both readings classified the offer as a paid service | 458 across 69 hosts |
| Same service label, price wording and offer type | 187 across 29 hosts |

**One website accounted for 160 of the 495 supported rows (32%).** That leaves 335 rows across the other 70 sites. That same website accounts for 90 of 187 exact matches. We will track providers separately so a single fee schedule does not dominate a market.

We found supported amounts on 3.25% of the leads in this pass. The first group's initial crawl yielded 51 of 3,098 (1.65%). The groups and link priorities differed. Neither rate estimates how often California firms publish fees. After this pass, 12,973 Overture hosts remain outside the register, including broader legal services and unresolved listings.

### How we checked the run

We tested five hosts first, then used the same public HTTPS crawler with robots checks, at least three seconds between requests per host, up to eight requests and up to three saved pages. We expanded link selection to include consultation and service pages. We saved no page on 933 hosts. We recorded 197 DNS failures, 186 connection or TLS issues, 151 URL or redirect issues, 96 access denials, 75 robots issues, 62 timeouts and 166 other outcomes. A failed or blocked visit tells us nothing about pricing.

We replayed the HTML and checked text hashes. We excluded two hosting placeholders. Luna read full staged text in batches by website. Three of the 42 pilot responses hit the output limit. We paused, reused the 39 completed readings and verified the pilot on three quoted amounts before scaling up. Luna returned 798 empty readings, flagged 123 as potentially incomplete and hit the output limit on 9 initial batches in total. We split long inputs into 30 smaller requests. All sections returned usable results for 6 of the affected batches, leaving 3 unresolved. The two pages with gaps covered document preparation and courier or filing rates. We retained partial results separately from benchmark offers.

We required a paid service or product, a service label and a positive currency amount inside a literal price quote matching both text and HTML. We withheld 100 paid rows that failed those checks and skipped 31 duplicate rows. We corrected token formatting on 26 rows without changing the quoted price.

We reconstructed each Sol request from Luna's results and checked the request hashes against the ledger. All 128 requests contained qualifying amounts. Sol received only the amount, excerpt and record ID. There were 0 responses with mismatched IDs and 0 extra item checks. No empty batches went to Sol. Of the 630 candidates, Sol rejected 29 and held 98. Another eight failed the final evidence check. Of 187 exact matches, 186 were service rows across 28 sites and one was a product. The 308 other supported amounts need a closer comparison of wording or scope.

**Estimated API cost was $2.265 of $5**, including the pilot and retries. Luna made 1,416 requests ($0.725) and Sol made 128 ($1.539). We retained the observations separately from reconciled offers.

## 18 December 2026 · What did a deeper crawl add?

**We found supported amounts on 25 more websites.** That brings the first California Overture group from 51 to 76 websites with at least one supported price. We examined all 1,422 hosts where the first crawl saved just one page. Of those, 15 already had a supported amount.

| Follow-up | Result |
|---|---:|
| Hosts with an HTTP response | 1,261 |
| Hosts with new pages | 1,207 |
| Additional pages saved | 3,223 |
| Paid price candidates checked by Sol | 64 |
| Amounts supported by the source | 57 rows across 33 hosts |
| Same service label, price wording and offer type in both readings | 21 rows across 14 hosts |

Of the supported rows, 46 came from websites where the first pass found no supported price. The other 11 came from 8 websites with earlier results. We count each website once across passes. Repeated offers, the scope of each service and the market where each price applies still need reconciliation.

### What changed

We reused the saved HTML and sitemaps to look beyond the original fee links. We followed same-site links to consultations, services, practice areas and nested sitemaps. We checked robots rules before reading, spaced requests by at least three seconds and limited each host to eight requests and three new pages. We held 3 sites after earlier access or server failures. No new page can also mean no suitable link, duplicate text or a failed request. It does not establish that a site publishes no prices.

### Evidence and cost

After a five-site crawl pilot, we replayed saved HTML and checked the text hashes. Luna 6 read 3,223 pages, including pages without a dollar sign. We required a paid service or product, a service label and a positive currency amount in a verbatim quote from the page. We suppressed repeated rows before sending Sol 6.2 the amount, excerpt and record ID. Luna labelled 81 rows as paid services. We withheld 16 for missing or mismatched evidence and skipped one duplicate. One of the 64 passed after we corrected the formatting of its currency token. Sol classified two of the 57 supported amounts as products. Both readings classified the other 55 as services. We kept the 36 rows where the readings differed separate from the 21 closer matches. The ledger replay verified 14 Sol requests covering 64 item checks, with zero empty requests. Luna flagged 36 responses as potentially incomplete and 0 batches lacked usable results.

Estimated API cost was **$0.688 of $5**, including the pilot and retries. Luna made 1,260 requests ($0.574) and Sol made 14 ($0.114). This pass added one website with a supported amount per 129 extra pages, compared with one per 49 pages in the first pass. These groups were selected differently.

## 18 December 2026 · First California crawl from Overture

**Sol found support for 118 quoted amounts across 51 websites.** We started with the 3,098 Overture hosts absent from the register that passed the first screening below. We checked the register again before crawling. Each host has a separate attempt record.

| Stage | Result |
|---|---:|
| Websites with at least one saved page | 1,872 of 3,098 |
| Pages saved | 2,498 |
| Websites showing any dollar amount | 397 |
| Prices sent to Sol | 132 from 53 websites |
| Amount supported | 118 from 51 websites |
| Also agreed on service label, price wording and offer type | 40 from 19 websites |

The last row is a subset of the supported amounts. Both readers identified 116 rows as legal work. They disagreed on whether the other two were products or services. Sol held 9 and rejected 1. Another 4 responses failed the final quote check. We kept the checks separate from the existing 3,625 provisional offer groups pending reconciliation of provider, terms, scope and fee market.

### Collection

We tested five sites first. We used the public HTML reader with robots checks, per-site delays, same-host links and sitemaps. We saved at most three pages per site and reproduced the text from the original bytes. We did not use paid rendering or retry blocked sites through another provider.

We saved no page on 1,226 hosts. We grouped those attempts by the recorded reason.

243 DNS · 182 URL or redirect · 272 connection or TLS · 77 robots · 140 access · 84 timeout · 228 other

We saved only one page on 1,422 sites. On 26 of the 51 websites with supported prices, those prices appeared only on the second or third saved page. Those later pages accounted for 79 supported rows. A useful next test is to look for overlooked fee pages on a sample of sites with a single capture. This run cannot estimate how often California firms publish fees.

### Extraction and checks

Luna 6 read 2,498 pages from 1,872 hosts after checking for protected material and a known hosting placeholder. The first 17 batches had no eligible prices, so we expanded the pilot to 33 batches. We reused the responses. Luna returned 1,511 observations across all categories. Of the successful responses, 1,072 had no observations and 85 flagged possible omissions. All 1,959 initial batches returned usable responses.

We required a paid service or product, a service label, a positive currency amount and a literal price within a quote that matched both the saved text and the HTML replay. Luna labeled 185 observations as paid. We skipped 3 repeated rows and withheld 50 rows with missing fields, ambiguous amounts or quotes that failed the evidence check. We recovered 2 additional checks by copying the exact currency token from Luna’s price wording when the separate token was blank or included a suffix. Both the quoted range and the hourly unit stayed intact.

Sol 6.2 received only the amount, its surrounding excerpt and an ID. Two responses contained a wrong ID. We discarded both sets of judgments and rechecked those ten prices individually. This gives 142 checks on 132 separate rows. We reconstructed every request from the stored responses and compared hashes with the ledger. All 38 Sol requests contained qualifying Luna prices. No empty batches went to Sol.

**Estimated API cost was $1.07 of the $5 cap.** The shared ledger includes the pilot and recovery attempts at standard uncached rates. Luna used 4,197,753 input and 686,069 output tokens across 1,959 requests ($0.763). Sol used 44,897 input and 22,162 output tokens ($0.311). No search tools ran.

## 18 December 2026 · Checking prices on 1,125 saved pages

**Sol supported 125 quoted amounts across 33 websites.** Both models identified 122 as legal work and one as a product. They disagreed on that distinction for two. The counts below describe the source lists. An office address alone cannot establish where a fee applies.

| Source list | Pages | Websites | Prices checked | Amount supported | Websites with support | Stricter matches |
|---|---:|---:|---:|---:|---:|---:|
| California gaps | 92 | 48 | 36 | 29 | 7 | 9 |
| North Carolina leads | 1,033 | 688 | 133 | 96 | 26 | 31 |
| Total | 1,125 | 736 | 169 | 125 | 33 | 40 |

A supported amount means Sol also found a paid offer with that amount in the quoted text. For 40 rows across 12 websites, the models also agreed on service label, price wording and offer type after normalizing case and spacing. The other 85 need review. Sol held 37 more and rejected seven. Scope, billing terms, market and repeat offers still need reconciliation. We kept the existing 3,625 provisional groups unchanged.

### What we sent to each model

1. We verified the saved HTML and text hashes. Luna 6 read all the saved text, including pages without obvious prices. We grouped pages by website. A 12-batch pilot included three paid excerpts for Sol. We reused the pilot responses. Three of 794 initial Luna batches reached the output limit. Nine smaller requests recovered all three. Of 800 successful responses, 490 returned no offers and 41 flagged possible incompleteness. Full page coverage does not measure how many offers we missed.
2. Luna returned 678 observations. We kept 467 free, percentage or other observations out of verification. Of 211 labeled paid, 159 initially passed the evidence checks. We skipped three repeats with identical website, service, price, quote, type and billing basis. The first 156 checks supported 112 amounts.
3. In eight cases Luna copied the price but left its separate currency field blank. In five it included a trailing plus sign. We copied the first exact currency amount from Luna's own price field and reran the same checks. The full terms, ranges and plus signs stayed in the source text. All 13 additional checks supported the amount. We withheld 39 other rows for missing fields, text mismatches or an ambiguous amount.
4. Sol 6.2 received only an ID, a positive monetary amount and the surrounding text. Each candidate required a service label, the literal price within the quote and that quote in both saved text and text recovered from HTML. We rebuilt and checked every request against the ledger. All 35 Sol calls contained eligible prices from Luna. No empty batches or negative samples went to Sol.

**Estimated cost was $0.72 against a $5 cap.** We used the project API with no search tools. The same ledger covered the pilot and recovery. Luna used 1,985,707 input and 298,491 output tokens over 803 calls ($0.348). Sol used 51,626 input and 26,872 output tokens ($0.372). These estimates use standard uncached rates. The previous discovery run had its own budget.

## 18 December 2026 · Adding Overture to California discovery

**Overture added 18,257 website leads outside the master register.** We staged 3,098 for the first crawl. We have yet to visit these sites or verify the firms behind them.

We read the 16 December 2026 [Overture Maps Places release](https://docs.overturemaps.org/guides/places/). We filtered by California bounds, a California primary address in the US and the attorney or law firm and legal service categories. Of 58,113 places, 42,327 listed a usable website address. Lowercasing hostnames and removing leading www and trailing dots left 29,396 distinct hosts.

| Comparison with the existing register | Hosts |
|---|---:|
| Already in the California Foursquare list | 11,102 |
| Known elsewhere in the register | 37 |
| New to the register | 18,257 |

We kept both sources. Foursquare also has 7,719 hosts absent from this Overture selection. For the first crawl we prioritized open attorney or law firm listings with legal wording in the name, one unambiguous website and no exact normalized name match to an existing candidate. We screened for intermediaries, shared domains, nonfirm activity and possible aliases. We retained the other 15,159 new hosts separately, including broader legal services and uncertain matches. Different hosts can belong to one firm. This comparison used public data and local processing. No model calls or new firm crawls ran on these leads.

## 18 December 2026 · Filling California gaps and testing North Carolina

We checked whether a state list can yield new law firm websites, and revisited incomplete California crawl records. We used the same public HTML reader for both. These are selected groups with different starting points. The results cannot rank the two states by how often firms publish prices.

| Source | Hosts attempted | Hosts with saved pages | Pages saved | Hosts showing a dollar amount |
|---|---:|---:|---:|---:|
| California gaps | 187 | 48 | 92 | 23 |
| North Carolina leads | 1,058 | 689 | 1,034 | 127 |

A dollar sign followed by a number can indicate a settlement, court charge or other amount. No fees were classified here. The register still has 3,625 provisional offer groups.

### California

Of 245 hosts without a direct attempt, we attempted 187. The remaining 58 include 14 with prior page or offer evidence, 29 directory or affiliate links, six questionable listings and nine held for access restrictions on related sites. At this point we had logged attempts for 18,763 of the 18,821 hosts in the original list. A crawl attempt can end at DNS, robots or an access restriction.

### North Carolina

We matched the [State Bar organization list](https://portal.ncbar.gov/Verification/corpList.aspx) against the [Overture Maps places dataset](https://docs.overturemaps.org/guides/places/) from 16 December 2026. We filtered by geographic bounds, North Carolina address and legal category, legal wording or a matching registered name. Of 5,433 organization names, 2,226 had a possible name match and 1,758 had at least one possible website. Some of these matches differ in legal suffix. We found 19 hosts already in the register. Of the 12 earlier name matches, two have the same host in both datasets, two have different hosts and eight lack a matching Overture record in this sample. We kept these separate.

We selected 1,058 new hosts with a unique normalized whole-name match, a single website, a legal category and no recorded closure. We held ambiguous, missing, intermediary and previously known sites separately. Of the sites with captures, 548 showed the normalized organization name and 511 showed both that name and a North Carolina marker on one page. Those text checks cannot establish provider identity or the market for a particular fee.

We tested small samples before scaling. The reader checks robots, paces requests, skips denied access and saves up to three pages per site. We re-read the raw HTML with the V0 reader and checked that every saved page reproduced the same text and hash. We kept one repeated hosting placeholder in the crawl history and excluded it from extraction. After checking the held-out inventory we staged 1,125 pages for future extraction. Existing offers and source evidence were unchanged.

### Ten follow-up checks

We ran ten Luna 6 requests with web search on the project API. Nine completed and New Jersey reached its output limit. We checked the references separately and kept access failures visible. We found no additional confirmed bulk roster of law firm websites.

| State | Follow-up finding |
|---|---|
| [CT](https://ctbaradmissions.jud.ct.gov/attorney-links) | The committee links to Attorney/Firm Look-up. The lookup itself did not load. Bulk access and website fields remain unknown. |
| FL | Luna located the Bar member directory and a membership data request. Direct reads were blocked. No request was filed. |
| [IN](https://myble.courts.in.gov/lawoffice) | The examiners list registration for law offices organized as PCs, LLCs or LLPs. The portal requires login for account access. No public firm export confirmed. |
| [MA](https://www.mass.gov/supreme-judicial-court-rules/supreme-judicial-court-rule-402-periodic-registration-of-attorneys) | The court describes attorney registration. The BBO lookup did not render. No firm roster confirmed. |
| MD | Luna identified the Judiciary attorney listing. Direct reads were blocked. An admission record alone does not demonstrate current practice. |
| ND | Luna located the court lawyer roster. The direct check could not confirm the search fields. |
| [NJ](https://dspace.njstatelib.org/server/api/core/bitstreams/5db03f29-aa35-4d76-8962-98224dcb9143/content) | A 2012 Judiciary notice confirms an attorney index. The API answer hit the output limit. The live index and firm coverage remain unverified. |
| SD | Luna identified a clerk-held attorney roll and separate entity filings. The statutory page required a browser. A public roster is unconfirmed. |
| TN | Luna identified the Board of Professional Responsibility directory. Direct verification was blocked. |
| [VT](https://www.vtcourts.gov/attorneys/attorney-licensing) | The judiciary links a dated Attorneys in Good Standing list. We verified the link on the licensing page and did not import individuals. |

**Cost.** The API reported 451,181 input and 31,583 output tokens. We counted all 59 search records, including 4 without a completed status, at $0.01 each. Using conservative token rates gives an estimated upper bound of $0.84 against a $5 limit. [Pricing](https://developers.openai.com/api/docs/pricing). This stage used no paid website discovery, rendering or fee extraction.

## 18 December 2026 · Master register and official sources

**Which firms have we already checked, and where can we find more?** We connected existing crawl logs, saved pages and price evidence to a private SQLite register. In parallel we checked public bar and court sources for all 50 states and DC. This run added no prices. It used no paid APIs and submitted no records requests.

### What the register tracks

| Unit | Count | Meaning |
|---|---:|---|
| Website hosts | 19,133 | Across the California leads and other collections, with leading www normalized |
| Provisional candidates | 19,024 | Working IDs for linking sources. One candidate can have several websites and one site can represent several firms |
| Crawl attempts | 21,626 | Includes retries and failures, with a separate log for 44 contact checks and 22 saved-page replays |
| Saved pages | 21,519 | The earlier all-services inventory across 7,681 hosts |
| Offer groups | 3,625 | Across 624 hosts and 623 candidate IDs. Original wording and the 4,086 source rows are preserved |
| North Carolina organization rows | 5,433 | Staged separately. No addition to the candidate count |

The register retains listing IDs, names, offices, aliases, timestamps, failures, page hashes and references to price evidence. The latest attempt and the last successful capture are separate. Office location and the market for a fee remain separate. Unknown timestamps stay blank. These counts do not establish a population of independent law firms.

**Identity checks.** A prior provider ID connects two hosts in the original preview. A shared hosting service can also put unrelated firms under one parent domain. We split 36 legacy groups where hosts lacked a common normalized name. This added 102 provisional records while preserving the original groups. Across the offer inventory, 76 hosts had multiple provider labels. They need a check before counting independent providers.

For future firm imports, we check the source and registration ID first. For new IDs we require a consistent name to link a website. Conflicting records, exact same-state name matches without a link and individual attorneys go to review. The register retains unmatched firms without URLs. A synthetic import tested repeats, a website change, a name collision, conflicting providers, an individual and a missing link. Replaying the historical import produced the same progress file. We checked database integrity, source links and totals. No independent accuracy audit ran.

### California coverage correction

The earlier first pass accounted for all 18,611 Foursquare groups. That hid gaps because the crawler could mark an entire group as seen after one attempt. We matched the 24,523 accepted listings to **18,821 website hosts**. Of those, 18,576 have a direct crawl attempt in the available logs. The remaining 245 fall into three groups.

| Missing direct attempt | Hosts |
|---|---:|
| Earlier price or page evidence exists | 14 |
| Another host on the same candidate was attempted | 108 |
| Check prior history and URL first | 123 |

After separating unrelated sites under shared domains, the California list has 18,713 provisional candidates. The corrected match links 7,599 of them to saved pages and 393 to 1,973 provisional offer groups. The earlier count of 7,600 used broad parent-domain matching. A California directory lead does not establish where a price applies. A failed crawl does not count as a website with no published fees.

### Official source checks by jurisdiction

**North Carolina is the first place to test matching.** Its [active organizations table](https://portal.ncbar.gov/Verification/corpList.aspx) has 5,433 distinct name strings. Twelve match existing names after normalization. All 12 remain separate pending stronger evidence. The other rows may also overlap. No website field appears in the table.

We found two more entity programs, one downloadable lawyer dataset, five lawyer searches with firm filters and 32 other lawyer or member routes. Ten jurisdictions remain unresolved. These categories describe the strongest evidence we found on this pass. No claim of completeness or permission for bulk reuse follows from public access.

We logged 186 URL checks across 51 jurisdictions, including failed requests. We retained snapshots and hashes privately when a page loaded. We used the earlier browser inspection for New York’s field list and California’s [LLP program](https://www.calbar.ca.gov/legal-professionals/entities/limited-liability-partnerships). Some sources below establish that a search exists without demonstrating its results. Bulk access, website fields and reuse terms remain unknown unless specified. Where a source did not load, the table identifies the attempted route.

| Jurisdiction | Best evidence | What we found |
|---|---|---|
| [AK](https://alaskabar.org/for-lawyers/member-directories/) | Lawyer route | The bar links to a directory of Alaska lawyers. |
| [AL](https://members.alabar.org/Member_Portal/Member_Portal/Member-Search.aspx) | Firm filter | Member search includes a firm field. Results are people. |
| [AR](https://arcourts.gov/administration/professional-programs) | Lawyer route | Court links to rosters and an attorney search. Roster retrieval failed. |
| [AZ](https://www.azbar.org/for-legal-professionals/practice-tools-management/member-directory/) | Firm filter | The professional directory accepts a firm or company name. |
| [CA](https://www.calbar.ca.gov/legal-professionals/entities/law-corporations-program) | Entity program | Separate law corporation and LLP programs. Request both lists separately. Neither covers every sole practice. |
| [CO](https://www.coloradolegalregulation.com) | Lawyer route | The regulator covers attorneys and licensed legal paraprofessionals. Its LLP search label alone does not establish partnership coverage. |
| CT (www.jud.ct.gov) | Unresolved | The judicial branch attorney and firm inquiry failed the TLS handshake. Check the firm search manually. |
| [DC](https://my.dcbar.org/memberdirectory) | Lawyer route | The DC Bar provides member search. |
| [DE](https://courts.delaware.gov/supreme/) | Lawyer route | The Supreme Court links to a public lawyer database. |
| FL (www.floridabar.org) | Unresolved | The bar directory could not be checked because its robots request returned 403. |
| [GA](https://www.gabar.org/member-directory/) | Lawyer route | The bar provides a member directory. |
| [HI](https://hsba.org/find-a-lawyer) | Lawyer route | The bar links to a member directory. |
| [IA](https://www.iowacourts.gov) | Lawyer route | The court links to attorney search. Use the court page because the target URL carries a session identifier. |
| [ID](https://isb.idaho.gov/licensing-mcle/attorney-roster-search/) | Lawyer route | State Bar roster accepts a last name or its beginning. |
| [IL](https://www.illinoiscourts.gov/eservices/certificate-of-registration-pursuant-to-supreme-court-rule-721/) | Entity program | The court describes certificates for specified firm structures. Public roster access remains unconfirmed. |
| IN (portal.courts.in.gov) | Unresolved | Could not verify the roll in the court portal. General help pages did not establish a firm list. |
| [KS](https://directory-kard.kscourts.gov/) | Lawyer route | Supreme Court attorney directory. |
| [KY](https://kybar.org/For-Members/Membership-Information-and-Requests/Mailing-List-Request) | Lawyer route | The bar restricts who may obtain its mailing lists and how they may use them. No benchmark permission assumed. |
| [LA](https://www.lsba.org/MD321654/MembershipDirectory.aspx) | Lawyer route | State bar membership directory. |
| [MA](https://www.massbbo.org/s/attorney-lookup) | Unresolved | The Board of Bar Overseers lookup returned a loading shell. State guidance covered referrals. |
| MD (www.mdcourts.gov) | Unresolved | The court lookup could not be checked because its robots request returned 403. |
| [ME](https://www.mebaroverseers.org) | Lawyer route | The board links to an attorney directory. The destination could not be checked. |
| [MI](https://www.michbar.org) | Firm filter | The bar describes a firm filter. The separate [address list page](https://www.michbar.org/About-Us/Contact-Us/Member-Address-Lists) concerns judicial campaigns. |
| [MN](https://lro.mn.gov/for-the-public/lawyer-registration-database-search-public/) | Lawyer route | The registration office links to its lawyer database. |
| [MO](https://mobar.org/site/For_the_Public/Official_Directory_of_Lawyers/site/content/For-the-Public/Lawyer_Directory.aspx) | Lawyer route | The bar links to its official directory of lawyers. |
| [MS](https://msbar.org/for-attorneys/membership-status-enrollment/) | Lawyer route | The bar describes address list rental for law-related use under an agreement. Phone numbers and bar numbers are excluded. |
| [MT](https://www.montanabar.org/For-Attorneys/Attorney-Directory) | Lawyer route | Bar attorney directory. |
| [NC](https://portal.ncbar.gov/Verification/corpList.aspx) | Entity list | Active organizations table contains names, responsible parties and approval dates. No website column. The separate [roster report](https://portal.ncbar.gov/Verification/roster.aspx) says content is pending. |
| [ND](https://www.sband.org/home) | Unresolved | The court lookup could not be verified. The association offers a lawyer finder. |
| [NE](https://www.nebar.com) | Lawyer route | The association links to the judicial attorney roster. The destination requires JavaScript. |
| [NH](https://www.nhbar.org) | Lawyer route | The bar links to member lookup and an attorney verification request. |
| NJ (www.njcourts.gov) | Unresolved | Court page returned 403. Association resources do not establish regulatory coverage. |
| [NM](https://www.sbnm.org/For-Public/I-Need-a-Lawyer/Online-Bar-Directory) | Lawyer route | The bar provides an online member directory. |
| [NV](https://nvbar.org/for-the-public/find-a-lawyer/) | Lawyer route | The state bar links to an attorney directory. |
| [NY](https://data.ny.gov/Transparency/NYS-Attorney-Registrations/eqw2-r5nb) | Download | Court data lists attorneys with office names and addresses. The 20 fields contain no website. Includes retirees and out-of-state attorneys. |
| [OH](https://www.supremecourt.ohio.gov/attorneys/attorney-registration/atty-registration-faqs/) | Lawyer route | The court links to [attorney search](https://www.supremecourt.ohio.gov/AttorneySearch/). Its corporate registration FAQ covers corporate counsel. |
| [OK](https://www.okbar.org/findalawyer/) | Lawyer route | Bar directory and member verification routes. |
| [OR](https://www.osbar.org/index.html) | Lawyer route | The licence directory accepts name, bar number and city. |
| [PA](https://www.padisciplinaryboard.org/for-the-public/find-attorney) | Lawyer route | The disciplinary board offers searches by name, ID, city or county. |
| [RI](https://www.courts.ri.gov/attorney-resources/Pages/Attorney-Registration.aspx) | Lawyer route | The judiciary describes its master roll of attorneys. Public export remains unknown. |
| [SC](https://www.scbar.org/for-lawyers/quicklinks/member-directory/) | Lawyer route | The bar points to court attorney search for public status checks. The target excludes this crawler. |
| [SD](https://ujs.sd.gov/for-attorneys/) | Unresolved | The judiciary page lists attorney resources and specialist appointments. A general roster remains unverified. |
| [TN](https://www.tba.org) | Unresolved | The association provides member search. Access to the disciplinary board could not be verified. |
| [TX](https://www.texasbar.com) | Lawyer route | The state bar offers Find a Lawyer. Individual search fields were not verified. |
| [UT](https://www.utahbar.org) | Lawyer route | The bar links to a joint attorney and LPP directory. The destination excludes this crawler. |
| [VA](https://vsb.org/Shared_Content/Directory/va-lawyer-directory.aspx) | Lawyer route | The bar directory accepts name and bar ID and distinguishes membership types. |
| [VT](https://www.vtbar.org/find-a-lawyer/) | Unresolved | The association offers a directory. The court register remains unverified. |
| [WA](https://www.mywsba.org/PersonifyEbusiness/LegalDirectory.aspx) | Lawyer route | The directory covers several licensed professions. The [public records page](https://www.wsba.org/about-wsba/contact-us/public-records) is a separate route. |
| [WI](https://lawyerhistory.wicourts.gov/) | Firm filter | The court status and history form includes a law firm field. |
| [WV](https://mywvbar.org/membership-search-members) | Lawyer route | Membership search is public. A PDF directory link alone does not establish bulk reuse. |
| [WY](https://www.wyomingbar.org/news-publications/wyoming-state-bar-legal-directory/) | Firm filter | The bar describes firm and county searches. It discontinued the printed directory. |

The next comparison should count previously unseen firm websites and source-backed offers per 100 new hosts and per dollar, using the same crawl and extraction process for both sources. Keep duplicate leads, failed access and missing URLs visible in that comparison.

## 18 December 2026 · Geography across 624 websites

**We kept all 3,625 offer groups.** We found contact addresses on 538 domains and provisional fee markets for 1,143 groups on 298 domains. The two fields answer different questions. A provider can advertise a price outside the state where it has an office.

| Evidence for the advertised market | Groups |
|---|---:|
| Two models agreed on the market | 198 |
| One model supplied a matching passage | 945 |
| Local or indicative estimate kept separately | 42 |
| Conflicting or insufficient evidence held for review | 98 |
| Market unknown | 2,342 |

Of the 1,143 provisional assignments, 1,039 pointed to one state, 37 to multiple states and 67 to nationwide availability. We counted each offer once. The new reading assigned a market to 724 groups with no previous hint and left 313 earlier hints outside the provisional set.

Among the 2,452 legal-work groups without an earlier classification flag, 692 had a provisional market across 241 domains. Of these, 282 pointed to California alone across 123 domains. This includes regional offers. Provider identity, comparable scope and possible repeats still need review.

### Sources and checks

1. We linked one positive price passage per group to 776 saved fee captures across 768 URLs. We matched 3,400 with the current text reader, 210 with the original HTML reader and 15 with saved text from a timed crawl. The last 15 lacked raw HTML in this inventory. For six long captures we used excerpts around the prices together with the opening and closing text. The original preview had nine records with conflicting provider IDs. We retained both IDs and withheld those office links.
2. Luna 6 first returned a multiple-state label with only one state in a development case. After clarifying the rule, all five controls passed. We grouped up to ten paid offers per page and kept separate evidence for each. The first pass produced 92 inconsistent unknowns and 36 failed citations. We reread those 128 offers individually and kept the original results. The number with provisional markets rose from 1,045 to 1,143.
3. We asked Sol 6.2 to read 377 offers independently in 118 batches. We sampled one batch from each of 25 randomly selected domains using seed 1812624. The other batches prioritized conflicts, broad claims, office differences and estimates. Agreement in the random sample rose from 73 to 89 of 96 after correction. Both readers returned unknown for 61. They agreed on 199 of 281 targeted cases. These are consistency checks. We did not obtain independent human labels.
4. We sought missing address evidence on 81 sites. We found direct contact or about links for 40 and retrieved 37 usable pages. One request timed out, one exceeded the crawl window and one returned 404. Eleven sites gained contact evidence from the new pages. We kept virtual and mailing labels separate and retained all original prices.

**Cost and decision.** The estimated incremental cost was $2.15 of a $15 ceiling at uncached rates for 1,105 Luna and 118 Sol requests. This run enriched the existing inventory. It added no new prices. We kept the price, wording, terms, geography and review flags available for filtering. No firm-level data or benchmark statistics were released.

## 18 December 2026 · Where does the price apply?

**Of 30 listings, 10 had an advertised price tied to a specific market.** One more listing gave a local estimate. We left 19 markets unresolved. We found published contact addresses on 25 sites after setting aside mailing, virtual, unidentified and non-law provider cases. An address alone never put a price on the map.

| Market supported by the offer | Listings |
|---|---:|
| California, including regional offers | 4 |
| Texas | 3 |
| Florida | 1 |
| Several named states | 2 |
| Local estimate, kept separate | 1 |
| Unresolved | 19 |

A California office advertised a review for buyers of Texas businesses. A provider offering formation nationwide listed a starting price for Florida LLCs. In both cases, the specific offer determined the market. We kept regional restrictions and counted each multistate offer once.

### What changed

Of 2,452 legal-work groups without classification flags, 2,014 lacked a market. The earlier excerpt filter had skipped all records in 1,649 of those groups. This pilot read the full saved fee pages and relevant supporting pages.

Of 15 previously unassigned cases in the pilot, two gained an advertised market, including one development case. A third yielded the local estimate. Of 15 with earlier geographic hints, eight had direct support for an advertised market. The rest stayed unresolved, including all four general US references. A national practice or a free nationwide consultation alone cannot establish where a paid rate applies.

### How we tested it

1. We selected one matching paid quote per site across 30 domains. We included one previously reviewed, duplicate-flagged case as a control. The other 29 came from unflagged legal work. We sampled three single-state hints outside California, three multistate hints, four US mentions, five California hints, six previously checked unknowns and eight skipped by the earlier filter. We used seed 181230, required the quote on the saved page and skipped two sites that failed selection checks. We used 68 saved pages in total. This targeted sample cannot estimate national coverage.
2. Luna 6 matched four of five initial market decisions. It assigned three states to the Texas transaction based on the firm's broader terms. After we gave the specific offer priority, it matched all five. We froze the rule for the other 25 sites.
3. Python required exact passages and checked page IDs. Sol 6.2 independently read 29 priced cases covering prior hints, proposed markets, uncertainties and a seeded six-site audit. After evidence checks the two outputs matched on 28, including unknowns. Two cases cited other pages for scope. One provider name failed exact matching and we checked the second extraction against the page.
4. We inspected the evidence. Five of the 25 held-out outcomes differed from the preliminary reading of excerpts. Fuller text supported four additional locations, including the local estimate. We withdrew one nationwide assumption. This was an internal check. We have no independent human accuracy score.
5. We fetched one linked contact or about page on each of four sites missing usable address evidence. All four returned. Rechecking those offers added one provider with three office states and revealed a virtual-only practice. No fee market changed.

**Cost and decision.** Estimated at uncached rates, 39 Luna requests and 33 Sol requests cost $0.369 against a $5 cap, including the repeated checks. We kept the underlying inventory unchanged. For the map, separate provider addresses from advertised markets. Retain a review queue for cross-page evidence, filing services, intermediaries and estimates. No benchmark statistic or firm-level data was published.

## 18 December 2026 · Reconciling four collections

**How many offers can we distinguish?** We linked 4,080 monetary records into **3,625 provisional groups across 624 domains**. Of these, 2,452 describe legal work with no outstanding classification flag. The rest include 492 unflagged support services, 33 unflagged products and 648 groups for review. An unflagged offer can still lack a market, an independent provider ID or a comparable scope.

### Sources and overlap

We reused saved evidence. We made no new crawl. The original preview contained 1,361 offers from 220 firms in 40 office states. We checked the copy against the original by SHA-256 and retained all preview IDs. The other collections covered many of the same pages.

| Source in matching order | Input records | Positive amounts in quoted evidence | Groups first seen here |
|---|---:|---:|---:|
| Original national preview | 1,361 | 1,361 | 1,361 |
| All services and markets | 2,344 | 2,344 | 2,105 |
| California business services | 378 | 372 | 157 |
| Earlier five-service shortlist | 3 | 3 | 2 |
| **Total** | **4,086** | **4,080** | **3,625** |

The last column assigns each group to its earliest source in the table. Changing the order changes that attribution. Five percentage or surcharge records and one zero-dollar listing remain in the evidence file. They did not go to either model. We combined 455 repeat rows in 380 groups, including 62 groups linking the original preview to later collections. The 309 groups still flagged as possible repeats prevent a definitive unique count.

### Classification and matching

1. We tested ten examples against earlier human decisions. Both readers passed the service and product checks on all ten and kept two entity types separate at the same price while linking each to its repeated listing. This small development test does not estimate overall accuracy.
2. Python checked for a positive amount in the saved quote and grouped possible matches by website and normalized amount. A dollar symbol and USD shared a matching bucket. Luna 6 classified service, practice, offer type, fee basis, unit and scope. A second grouping step organized 1,930 detailed labels into 69 service families for filtering. The original wording stays available.
3. Sol 6.2 read 2,099 monetary records independently. These covered 1,807 potential matches, 241 additional fee or type conflicts and 51 further random audit records. Sol then checked fuller excerpts for 1,562 flagged or disputed records alongside 423 related records. These stages overlap. No empty extraction batch went to Sol.
4. We linked records when the readers agreed on the match and the group passed checks for conflicting terms, units, types and market hints. Separate original preview IDs stayed separate. A duplicate flag with an explicit agreed link counted as a match when the checks passed. Disputed links stayed visible. One domain can contain multiple providers. Different sites, amount formats or range endpoints can hide repeats.
5. We checked 1,616 location records against the saved passages. Office state and fee market are separate. The market field is a lead for review. A US reference can describe federal work. The collection does not provide a representative sample of national prices.

### Review and coverage

| Primary question | Groups |
|---|---:|
| Does another listing describe this offer? | 309 |
| What amount or billing basis applies? | 127 |
| What work does the fee cover? | 107 |
| Who provides the service? | 95 |
| Which services share the price? | 5 |
| Should this record be excluded? | 5 |

The possible repeats form 115 domain-and-amount sets. We retained all source rows and linked the related IDs for review.

A random audit used 80 monetary records sampled without replacement from sorted source IDs with seed 18122026. The readers agreed on offer type for 77, billing basis for 72 and the review flag for 60. Agreement cannot establish accuracy. We did not test pages with no detected offers in this run.

Only 503 groups had a single state hint, including 404 in California. The remaining groups had no established market (2,893), a US reference (184) or multiple markets (45). We screened for fixed legal work with no classification flag, a single state hint, dollar pricing and no time or page rate. California LLC formation was the only detailed state and service pairing to reach five domains. The seven listings include discounts, a two-entity package and differences in filing fees. We withheld the median. The next check is provider independence and equivalent scope.

### Cost and corrections

The estimated incremental cost was **$3.94 of $25**. The shared ledger reserved each request before dispatch and recorded all 824 replies at uncached rates. Luna accounted for about $0.44 and Sol for $3.50. That is about $0.0016 per unflagged legal-work group for this reconciliation alone. Earlier discovery and extraction, human time and future review are excluded.

The first verification attempt expected a service field that the shorter response format omitted. We fixed the validator and repeated the checks. The estimate includes all 23 discarded replies, about $0.21. We also split one 18-record location batch after its IDs failed to reconcile. The results above include the recovered records. No firm-level dataset or benchmark statistic was released.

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
