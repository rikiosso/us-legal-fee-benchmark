# Benchmark experiment log

[Project overview](README.md) · [Comparison rules](docs/rules.md)

Each entry records the question, source population, selection rules, checks, cost and decision. For future runs, write the plan before spending, replay the routing on saved examples, then reconcile the results against the request ledger. Record failed experiments and changes alongside successful ones.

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
