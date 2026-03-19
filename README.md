# SearchHive Python SDK

Python SDK for the [SearchHive](https://searchhive.dev) REST API — SwiftSearch, ScrapeForge, and DeepDive.

## Install

```bash
pip install -e /path/to/searchhive-sdk-python
```

## Quick Start

```python
from searchhive import SearchHive

client = SearchHive(api_key="sk_live_xxx")

# SwiftSearch — search + optional auto-scrape
results = client.swift_search("latest AI news", max_results=5, auto_scrape_top=3)
print(f"Credits used: {results.credits_used}, Remaining: {results.remaining_credits}")
for r in results.search_results:
    print(r.title, r.link)
for s in results.scraped_content:
    print(f"  Scraped: {s.url} — {s.title}")

# ScrapeForge — scrape any URL
page = client.scrape_forge("https://example.com")
print(page.title, page.text[:200])
print(f"Credits used: {page.credits_used}")

# DeepDive — deep research across multiple pages
report = client.deep_dive("quantum computing breakthroughs 2025", max_pages=10)
print(report.summary)
print(f"Scraped {len(report.scraped_content)} pages")

# Batch scrape
pages = client.batch_scrape(["https://a.com", "https://b.com"])
for p in pages:
    print(p.url, p.title)

# SwiftSearch with contacts & social profiles
results = client.swift_search(
    "Acme Corp contact info",
    include_contacts=True,
    include_social=True,
)
for c in results.contacts:
    print(f"{c.type}: {c.value} (from {c.source_url})")
for s in results.social_profiles:
    print(f"{s.platform}: @{s.username}")
```

## Async Usage

```python
import asyncio
from searchhive import AsyncSearchHive

async def main():
    async with AsyncSearchHive(api_key="sk_live_xxx") as client:
        results = await client.swift_search("python async await")
        print(results.search_results[0].title)

asyncio.run(main())
```

## Backwards Compatibility

Old method names still work as aliases:

| Old Name | New Name |
|----------|----------|
| `client.search()` | `client.swift_search()` |
| `client.scrape()` | `client.scrape_forge()` |
| `client.research()` | `client.deep_dive()` |
| `client.batch_scrape()` | `client.batch_scrape()` (unchanged) |

Old model names are also aliased: `SearchRequest` → `SwiftSearchRequest`, `ScrapeResponse` → `ScrapeForgeResponse`, etc.

## Error Handling

```python
from searchhive import SearchHive, SearchHiveError, AuthenticationError, RateLimitError

try:
    client.swift_search("test")
except AuthenticationError as e:
    print(f"Bad key: {e}")
except RateLimitError as e:
    print(f"Slow down: {e}")
except SearchHiveError as e:
    print(f"API error ({e.status_code}): {e}")
```

## Configuration

```python
client = SearchHive(
    api_key="sk_live_xxx",
    base_url="https://www.searchhive.dev/api/v1",  # default
    timeout=30.0,
)
```

## License

MIT
