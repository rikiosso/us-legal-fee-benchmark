# US legal fee benchmark

I’d start in California and take the first five services nationwide before adding new ones.

**February is the launch target.** I’ll propose interim dates after the first large California run. Crawling and classifying a larger sample will help us measure how often firms publish comparable fees and how many offers we can verify each week.

[How it works](#how-it-works) · [Technical design](docs/design.md) · [Pilot results](docs/pilot.md) · [Decisions for review](#which-fees-belong-together) · [Python example](#run-the-example)

## How it works

[![Collection from Foursquare, a proposed State Bar check, independent readings by Haiku and Sonnet, Python checks, review and release](docs/pipeline.svg)](docs/pipeline.svg)

I’d show the source and date for every verified listing. I’d publish a median when at least five independent firms quote fixed fees for comparable work.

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
| **Price range** · $1,050 to $6,500 for an operating agreement | Show the full range. Exclude it from the fixed-fee median. Using the midpoint would invent a fee. |
| **Page tiers** · Contract review starts at $495 for up to 10 pages, $595 for 11 to 25 and $725 for 26 to 50 | Keep all three starting prices. Compare reviews within the same page band. Count the $495 only once, even though it also appears in the headline. |
| **LLC members** · $2,295 for a single-member LLC and $2,795 for a multi-member LLC | Keep both prices under LLC formation. Label each offer by member count. |
| **Different entities** · The firm lists LLC formation and incorporation separately at $1,750 each | Keep two offers in separate comparisons. An LLC and a corporation are different legal entities. |
| **Formation package** · From $1,500 to form a company, including filings and an operating agreement or bylaws | Keep $1,500 only as a starting price for formation. Exclude it from the fixed-fee median. The firm includes the documents in the setup fee, so I can’t price them separately. |
| **Multi-service bundle** · $7,950 for formation, trademark registration, an NDA and more | Exclude the full $7,950 from all three comparisons. Trademark registration and NDA drafting are separate jobs, and the firm gives no price for any one of them. |

I’d show every offer and use each firm’s lowest comparable fixed fee once in the median. **For LLC formation, would you also want separate medians by member count once we have enough firms?**

[More cases and the full rules](docs/rules.md) cover redlines, specialist reviews, filing fees, promotions and location.

## First release

The January targets are a first review of the data and a searchable site for testing. The California results will guide which states and services we include at launch.

I propose publishing a dated download under the Open Database License 1.0. The production code, saved pages and review notes would stay private.

## Run the example

The [Python example](example/comparison.py) uses fictional offers to show how the firm count affects the median. Run it from the repository root with Python 3.10 or later. It needs no external packages or API keys.

```sh
python3 example/comparison.py
python3 -m unittest discover -s example
```
