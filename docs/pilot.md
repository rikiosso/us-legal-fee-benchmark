# What the California pilot measured

[Overview](../README.md) · [Rules](rules.md) · [Technical design](design.md)

I started with 54 hand-labeled offers across 20 development pages in batches of five. I used disagreements to refine the definitions. Those cases helped design the rules. They cannot measure performance on unseen firms.

## What will set the schedule

For the first larger run, I’ll report these figures for each service. They’ll determine how many states we can process together and when each comparison will be ready.

| Question | Measure |
| --- | --- |
| Can we reach the firms? | Track firms with a website and sites with readable pages separately. |
| How often do we find a comparable fee? | Count distinct firms with a verified offer among the firms reviewed. Report incomplete searches separately. |
| How fast can we verify offers? | Count decisions per week, manual review time and unresolved cases. Check a sample of pages where the readers found nothing. |
| Where can we publish a comparison? | Count independent firms in each market offering the same work on comparable terms. |

## Finding examples

In a separate ten-minute search for California services, I tried 32 domains and both readers processed 17. They agreed on service and amount for 13 offers. Two of those matches came from one previously seen firm. Its page priced LLC formation and incorporation separately at $1,750 each. Both readings agreed on the type of price and the market check placed the offers in California. These are two candidates for manual review from one provider. Neither figure is a market statistic. Searching for fees helps find examples, but it selects for firms that publish prices.

## A ten-minute random sample

I screened California listings from the saved Foursquare file and grouped likely duplicates before looking for fees. I drew 500 groups at random without replacement. Previously seen firms remained eligible. No search results were substituted. The ten minutes covered crawling, reading and follow-up checks. Preparing the sample and replaying the evidence took place separately.

| Step | Recorded result |
| --- | ---: |
| California listings without a recorded closure date | 67,170 |
| Listings carrying a website | 51,676 |
| Listings retained after screening | 24,523 |
| Distinct website domains retained | 18,821 |
| Candidate firms after grouping | 18,611 |
| Sampled and attempted | 500 |
| Sites with readable text | 177 |
| Pages saved | 404 |
| Sites with at least one dollar amount | 47 |
| Sites with offers for a target service | 1 |
| Offers matched by both readers on that site | 6 |
| Offers that passed the California checks in the timed run | 0 |

Website fields were present on 76.9% of the 67,170 directory entries. The crawler retrieved readable text from 35.4% of the 500 sampled candidates with websites. Those percentages have different denominators.

All 177 readable sites went through both readers. On 176 they found no target offer in the captured pages. One required review. A dollar figure might be a settlement, a court charge or the cost of an unrelated service.

### Why 323 sites remain unknown

| Reason | Sites |
| --- | ---: |
| Domain lookup failed | 100 |
| Crawler stopped at a robots.txt redirect | 69 |
| TLS connection or certificate failure | 52 |
| Site returned HTTP 403 | 35 |
| Too little readable text | 25 |
| Link outside the allowed scope | 20 |
| Explicit robots.txt prohibition | 7 |
| Other access or response issues | 15 |

The directory also contained stale entries and misclassified businesses. We recovered text from 79 of 169 groups with a listing refreshed since 2025, and 98 of 331 last refreshed earlier. Dropping the older group would change the sample.

**This run cannot establish how often California firms publish prices.** It excluded listings without websites, firm identity remains unverified, and we examined at most five pages per site.

### What changed after collection

Draw 348 was the only site with matching offers. It showed default Florida and general formation prices. The readers disagreed about geography. One follow-up also failed a reference check. I held all six offers. A separate check of the California link found three LLC tiers, each including a $70 filing fee. All three came from the same provider. I kept those observations outside the timed totals.

I added two changes and tested them offline. The crawler now gives California service links priority and handles restricted redirects between the same site's bare and www addresses for robots.txt. Neither change has a measured live gain yet.

### What collecting other services would change

The search started from a general directory of legal businesses. The two readers looked for five transactional services. A page outside those categories can still contain useful prices. One captured page offered a $100 consultation outside Orange County, free in the local office, with a credit toward retained work. Another described a $199 conditional surcharge on an expungement. Treating both dollar amounts as standalone service fees would erase those conditions.

I’d retain the full pages we reach and index additional potential services with the original wording. A full pass through the directory is compatible with this design. It cannot recover services from pages the crawler never visited. The pilot limited visits to five pages per domain and selected links for the first five services.

### Next test

Replay the same sample to isolate changes in retrieval. Then freeze the rules and evaluate on fresh firms. Review a sample of pages with no extracted offers and check for missed links. Report missed prices, false inclusions, disagreements and unresolved cases separately. Keep targeted searches for more listings separate from the random sample.
