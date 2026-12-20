# Paid Chrome Extensions & US Paid iOS Apps Opportunity Dataset (2026)

An open MIT-licensed research sample of **verified paid/freemium Chrome extensions and US paid iOS apps** curated from over **310,000+ Chrome Web Store extensions** and **5.3M+ App Store records**—highlighting high-demand niches where solo developers can build faster, cleaner alternatives.

- **Open Sample in this Repo (MIT License):** 30 verified products (15 paid/IAP Chrome Extensions + 15 US Paid iOS Apps, including 13 high pain-point gaps rated below 4.2★) in CSV & JSON + Python opportunity-gap analyzer. [Download the free CSV or JSON](https://github.com/WooodHead/paid-chrome-extensions-ios-apps-2026/releases/tag/sample-v1.0).
- **Full 300-Product Verified Database (CSV + JSON):** [windseed.app/app-niches-database](https://windseed.app/app-niches-database) (150 Paid Chrome Extensions + 150 US Paid iOS Apps, 60 pain-point gaps `<4.2★`).
- **Companion Micro-SaaS Pricing Dataset (500 Products):** [windseed.app/niche-database](https://windseed.app/niche-database)
- **Both full datasets:** [WindSeed early-bird pass](https://windseed.app/app-niches-database?utm_source=github&utm_medium=readme&utm_campaign=first_sale&utm_content=paid-chrome-extensions-ios-apps-2026) · $9 one time for 500 micro-SaaS listings and 300 app and extension listings. [Order the same datasets on WURK ($9)](https://wurk.fun/store/38791621-0965-4c14-ae9d-9758d544593c).

## Key 2026 Findings (300-Product Benchmark)

- **150 Paid/IAP Chrome Extensions** with 3,000–250,000 active users and verified in-app purchase or paid-upfront monetization.
- **150 US Paid iOS Non-Game Apps** with 150–50,000+ ratings across Productivity, Utilities, Graphics & Design, Music, Education, and Health tools.
- **60 High Pain-Point Gaps (`<4.2★`)**: Incumbents with tens of thousands of active users or thousands of ratings but sub-4.2★ scores—clear signals of outdated UX, bloat, or broken workflows ready for modern solo alternatives.

## Sample Preview (Top 15 of 30 Open Rows)

| Platform | Product | Category | Monetization | Scale | Rating | Signal |
|---|---|---|---|---:|---:|---|
| Chrome Extension | [Wikiwand - Wikipedia Modernized](https://chromewebstore.google.com/detail/emffkefkbkpkgpdeeooapgaicgmcbolj) | productivity/workflow | Freemium / IAP | 200,000 users | 3.67★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Sticky Notes 3.8 - Super Quick & Persona](https://chromewebstore.google.com/detail/plpdjbappofmfbgdmhoaabefbobddchk) | productivity/workflow | Freemium / IAP | 100,000 users | 3.97★ | High pain-point gap (<4.2★) |
| Chrome Extension | [XTranslate](https://chromewebstore.google.com/detail/gfgpkepllngchpmcippidfhmbhlljhoo) | productivity/education | Freemium / IAP | 40,000 users | 4.09★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Clarify AI: YouTube Summaries & Transcri](https://chromewebstore.google.com/detail/ogihgbocgnbhhdcmcolhipjhkmkecpeg) | productivity/tools | Freemium / IAP | 20,000 users | 4.14★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Volume Booster - Increase sound](https://chromewebstore.google.com/detail/kjlooechnkmikejhimjlbdbkmmhlkkdd) | productivity/workflow | Freemium / IAP | 100,000 users | 3.79★ | High pain-point gap (<4.2★) |
| Chrome Extension | [UnTrap for YouTube — Block Shorts, Remov](https://chromewebstore.google.com/detail/enboaomnljigfhfjfoalacienlhjlfil) | lifestyle/well_being | Freemium / IAP | 100,000 users | 2.76★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Twitter Follower](https://chromewebstore.google.com/detail/hcghlfjkhaigchnbbkbcgadlnckobaei) | lifestyle/social | Freemium / IAP | 7,000 users | 3.36★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Context Menu Search](https://chromewebstore.google.com/detail/ocpcmghnefmdhljkoiapafejjohldoga) | productivity/tools | Freemium / IAP | 90,000 users | 3.92★ | High pain-point gap (<4.2★) |
| Chrome Extension | [Homey: Productivity New Tab](https://chromewebstore.google.com/detail/lllnjdmfnfjifcfpppjmcnanpokikcpl) | make_chrome_yours/functionality | Freemium / IAP | 90,000 users | 4.79★ | Strong incumbent (4.65★+) |
| Chrome Extension | [Open SEO Stats(Formerly: PageRank Status](https://chromewebstore.google.com/detail/hbdkkfheckcdppiaiabobmennhijkknn) | productivity/developer | Freemium / IAP | 200,000 users | 4.39★ | Solid proven demand (4.2–4.6★) |
| Chrome Extension | [Web Highlights: PDF & Web Highlighter + ](https://chromewebstore.google.com/detail/hldjnlbobkdkghfidgoecgmklcemanhm) | productivity/workflow | Freemium / IAP | 200,000 users | 4.8★ | Strong incumbent (4.65★+) |
| Chrome Extension | [FC27 Enhancer - SBC Solver, Trader & Key](https://chromewebstore.google.com/detail/boffdonfioidojlcpmfnkngipappmcoh) | lifestyle/fun | Freemium / IAP | 200,000 users | 4.51★ | Solid proven demand (4.2–4.6★) |
| Chrome Extension | [ChatGPT Exporter - ChatGPT to PDF, MD, a](https://chromewebstore.google.com/detail/ilmdofdhpnhffldihboadndccenlnfll) | productivity/workflow | Freemium / IAP | 200,000 users | 4.92★ | Strong incumbent (4.65★+) |
| Chrome Extension | [Quizard AI - Homework Tutor](https://chromewebstore.google.com/detail/kfnboibnjcpldbmeielppdepcpliogeb) | productivity/education | Freemium / IAP | 20,000 users | 4.91★ | Strong incumbent (4.65★+) |
| Chrome Extension | [Tally — Claude token counter](https://chromewebstore.google.com/detail/baicaaiepddopbodaccgfffdimceidbp) | productivity/tools | Freemium / IAP | 90,000 users | 4.54★ | Solid proven demand (4.2–4.6★) |

## Quick Start

```bash
python3 scripts/analyze_gaps.py data/sample-30-paid-extensions-ios-apps.csv
```

## Files

- `data/sample-30-paid-extensions-ios-apps.csv` — Ready for Excel, Google Sheets, Notion, Airtable
- `data/sample-30-paid-extensions-ios-apps.json` — Structured JSON for scripts & LLM analysis
- `scripts/analyze_gaps.py` — Zero-dependency Python analyzer for pain-point opportunity gaps

## License

MIT License — free to use, fork, and reference for research, market validation, and developer tools.
