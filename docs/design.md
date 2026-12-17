# Technical design

[Overview](../README.md) · [Rules](rules.md) · [Pilot](pilot.md)

![Collection, two independent AI readings, validation, review and publication](pipeline.svg)

## 1. Build a list before looking for prices

The pilot reads the local Foursquare Open Source Places file with DuckDB. It filters the US legal listings to California, skips recorded closures, screens out obvious nonfirms and directory links, and keeps the exclusion reason. It groups domains and combines likely aliases when normalized names match alongside a phone number or address. The sample stores the seed, directory fingerprint, source identifiers and order of selection.

**Proposed registration check.** I’d request current law corporation and LLP records from the State Bar of California. I’d look for a registration identifier, legal name, current status, office location and effective date where available. No request has been submitted. I’d compare both lists in both directions, retain unmatched records and investigate ambiguous matches. Those two registration types cannot cover every sole practice. A directory entry alone cannot prove a firm is active.

## 2. Preserve the original page

Python and HTTPX fetch each site’s access rules, homepage and selected links. The trial allowed up to five pages per domain and eight requests, including the access check. It spaced requests at least three seconds apart and respected longer site delays. No retries through other identities. The trial used 18 parallel collection workers across domains.

When static HTML was too sparse, Playwright could render selected JavaScript using captured resources with further browser networking blocked. The original bytes, rendered copy, URL, timestamp, status and SHA-256 digests remain linked. A refusal and a readable page with no qualifying offer get separate outcomes.

## 3. Interpret the saved pages independently

The pilot sent each site’s captured text to Haiku and Sonnet independently. Each returned structured JSON. The readers interpret service, scope, amount, unit, filing conditions and advertised market. An empty array is valid. Each offer carries contiguous source text and separate evidence for location and government charges.

Python checks literal evidence against a single captured page and compares the two records. It inventories dollar occurrences, including repetitions and range endpoints, and sends uncovered amounts for a second reading. A missing or invalid answer creates a review item. Agreement on the amount alone cannot settle the market or scope.

## 4. Review, compare and release

I’d check the firm, the offer’s market and unresolved terms before grouping. For the proposed production store, MySQL would link firms, aliases, captures, readings, evidence, review decisions and editions. pandas would calculate summaries from approved comparison groups. The pilot uses local files.

Before a release, I’d check unseen firms against manual labels, including pages with no relevant fees. I’d record the rule version, model and prompt versions and source fingerprints. The web view and download would use the same approved edition. The project leads would approve publication in writing.

## 5. Collect broadly and compare in stages

The first five services define the first comparisons. The raw collection can cover more. A broad first pass would save general fee schedules alongside state-specific pages, including offers outside the current definitions. I’d preserve the original text, amount, unit, conditions, source and date for each potential offer. When a service enters scope, I can reread those snapshots before fetching missing or outdated pages.

A state setting can reuse a service definition, but each new state still needs checks for local filings, terminology and where an offer applies. A new service needs its own definition, examples of exclusions and a unit of comparison. For instance, matching a contract review requires page count and type of work. Matching a consultation can require duration, location and whether the fee is credited against later work.

### Test the trade-off

Use the same domains and request allowance for a broad fee-page search and a search focused on the five services. Separately compare a general extraction prompt and a five-service prompt on identical saved pages. Label the pages before reading either result. Score verified offers for the original five, missed offers, false inclusions, additional services found, review time and cost per verified offer. Track sites with no readable evidence separately.

If the broader approach recovers more useful offers at the same review cost and accuracy, use it. No head-to-head trial has established which approach wins.

## Source references

- [Foursquare data fields](https://docs.foursquare.com/data-products/docs/places-os-data-schema)
- [State Bar law corporations](https://www.calbar.ca.gov/legal-professionals/entities/law-corporations-program) and [limited liability partnerships](https://www.calbar.ca.gov/legal-professionals/entities/limited-liability-partnerships)
- [State Bar public records portal](https://calbarca.nextrequest.com/)
