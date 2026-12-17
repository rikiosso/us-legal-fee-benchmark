# US legal fee benchmark

I’d start in California and take the first five services nationwide before adding new ones.

**February is the launch target.** I’ll propose interim dates after the first large California run. Crawling and classifying a larger sample will help us measure how often firms publish comparable fees and how many offers we can verify each week.

[Technical design](docs/design.md) · [Decisions for review](#which-fees-belong-together) · [Pilot results](docs/pilot.md) · [Python example](#run-the-example)

## Phases

| Phase | Proposed approach |
| --- | --- |
| **1 · California** | Start with LLC formation, incorporation, LLC operating agreements, contract review and NDAs. Use Foursquare to find firms and request State Bar records to check for gaps. |
| **2 · More states** | Reuse the same service definitions across states. Check local filing charges and where each offer applies. Add states in parallel as coverage grows. |
| **3 · More services** | Save full fee schedules from the start. Revisit them to identify other services and define which offers cover the same work across firms. |

## What I’ve tested

I reviewed 20 pages by hand to test the extraction rules. In a separate [California pilot](docs/pilot.md), the crawler tried 500 randomly selected sites. Haiku and Sonnet independently read the 404 pages it retrieved from 177 sites.

## Which fees belong together?

These are examples from the pages I reviewed. **Which of these decisions would you change?**

| What the firm advertised | How I’d treat it |
| --- | --- |
| **A choice** · Standalone operating agreement **or** bylaws from $950 | Either document starts at $950. Record the offer once. Use it as a starting price for an operating agreement. |
| **A package** · A formation package from $1,500 includes an operating agreement or bylaws | The price buys the whole formation package. Neither document has a separate price. |
| **A bundle** · $7,950 for formation, trademark work, an NDA and more | Keep the bundle separate. I can’t tell what the firm charges for any one service. |
| **A range** · $1,050 to $6,500 for an operating agreement | Show both ends of one range. Leave it out of the fixed-fee median. A midpoint would be a price the firm never quoted. |
| **Page tiers** · Contract review from $495 for up to 10 pages, $595 for 11 to 25 and $725 for 26 to 50 | Keep all three starting prices. Compare reviews of similar length. The headline repeats $495, so there’s no fourth offer. |
| **LLC members** · $2,295 for one member and $2,795 for multiple members | Keep both offers under LLC formation and record the member count on each. The firm still counts once per comparison. |
| **Different entities** · LLC formation and incorporation each listed at $1,750 | Keep two offers. Forming an LLC and forming a corporation are different services even when the prices match. |

**How much weight should one firm get?** I’d show every offer but use each firm’s lowest comparable fixed fee for the median. That gives each firm one vote. Would you find that useful, or would you want to see separate medians by member count when there’s enough data?

[More cases and the full rules](docs/rules.md) cover redlines, specialist reviews, filing fees, promotions and location.

## How it works

[![Collection from Foursquare, a proposed State Bar check, independent readings by Haiku and Sonnet, Python checks, review and release](docs/pipeline.svg)](docs/pipeline.svg)

I’d show the source and date for every verified listing. I’d publish a median when at least five independent firms quote fixed fees for comparable work.

## First release

The January targets are a first review of the data and a searchable site for testing. The California results will guide which states and services we include at launch.

I propose publishing a dated download under the Open Database License 1.0. The production code, saved pages and review notes would stay private.

## Run the example

The [Python example](example/comparison.py) uses fictional offers to show how the firm count affects the median. Run it from the repository root with Python 3.10 or later. It needs no external packages or API keys.

```sh
python3 example/comparison.py
python3 -m unittest discover -s example
```
