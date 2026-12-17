# US legal fee benchmark

I’d start in California and take the first five services nationwide before adding new ones.

**February is the launch target.** I’ll propose interim dates after the first large California run. Crawling and classifying a larger sample will help us measure how often firms publish comparable fees and how many offers we can verify each week.

[Technical design](docs/design.md) · [Comparison rules](docs/rules.md) · [Pilot results](docs/pilot.md) · [Python example](#run-the-example)

## Phases

| Phase | Proposed approach |
| --- | --- |
| **1 · California** | Start with LLC formation, incorporation, LLC operating agreements, contract review and NDAs. Use Foursquare to find firms and request State Bar records to check for gaps. |
| **2 · More states** | Reuse the same service definitions across states. Check local filing charges and where each offer applies. Add states in parallel as coverage grows. |
| **3 · More services** | Save full fee schedules from the start. Revisit them to identify other services and define which offers cover the same work across firms. |

## What I’ve tested

I reviewed 20 pages by hand to test the extraction rules. In a separate [California pilot](docs/pilot.md), the crawler tried 500 randomly selected sites. Haiku and Sonnet independently read the 404 pages it retrieved from 177 sites.

## How it works

[![Collection from Foursquare, a proposed State Bar check, independent readings by Haiku and Sonnet, Python checks, review and release](docs/pipeline.svg)](docs/pipeline.svg)

I’d show the source and date for every verified listing. I’d publish a median when at least five independent firms quote fixed fees for comparable work. A firm with several offers would count once in each comparison.

## First release

The January targets are a first review of the data and a searchable site for testing. The California results will guide which states and services we include at launch.

I propose publishing a dated download under the Open Database License 1.0. The production code, saved pages and review notes would stay private.

## Run the example

The [Python example](example/comparison.py) uses fictional offers to show how the firm count affects the median. Run it from the repository root with Python 3.10 or later. It needs no external packages or API keys.

```sh
python3 example/comparison.py
python3 -m unittest discover -s example
```
