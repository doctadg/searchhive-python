"""SearchHive API client - sync and async."""

from __future__ import annotations

from typing import Optional

import httpx

from .exceptions import raise_for_status
from .models import (
    BatchScrapeRequest,
    DeepDiveRequest,
    DeepDiveResponse,
    HealthResponse,
    ScrapeForgeRequest,
    ScrapeForgeResponse,
    SwiftSearchRequest,
    SwiftSearchResponse,
)

DEFAULT_BASE_URL = "https://www.searchhive.dev/api/v1"
USER_AGENT = "searchhive-python/0.2.0"


class SearchHive:
    """Synchronous SearchHive API client."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 60.0,
    ) -> None:
        self._client = httpx.Client(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    # --- Branded methods ---

    def swift_search(
        self,
        query: str,
        max_results: int = 10,
        auto_scrape_top: Optional[int] = None,
        include_contacts: bool = False,
        include_social: bool = False,
    ) -> SwiftSearchResponse:
        body = SwiftSearchRequest(
            query=query,
            max_results=max_results,
            auto_scrape_top=auto_scrape_top,
            include_contacts=include_contacts,
            include_social=include_social,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/swiftsearch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return SwiftSearchResponse.model_validate(resp.json())

    def scrape_forge(
        self,
        url: str,
        extract: Optional[list[str]] = None,
        wait_for: Optional[str] = None,
        timeout: Optional[int] = None,
        use_browser: bool = False,
    ) -> ScrapeForgeResponse:
        body = ScrapeForgeRequest(
            url=url,
            extract=extract,
            wait_for=wait_for,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/scrapeforge", json=body)
        raise_for_status(resp.status_code, resp.text)
        return ScrapeForgeResponse.model_validate(resp.json())

    def deep_dive(
        self,
        query: str,
        max_pages: int = 5,
        extract_content: bool = True,
        include_domains: Optional[list[str]] = None,
        exclude_domains: Optional[list[str]] = None,
    ) -> DeepDiveResponse:
        body = DeepDiveRequest(
            query=query,
            max_pages=max_pages,
            extract_content=extract_content,
            include_domains=include_domains,
            exclude_domains=exclude_domains,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/deepdive", json=body)
        raise_for_status(resp.status_code, resp.text)
        return DeepDiveResponse.model_validate(resp.json())

    def batch_scrape(
        self,
        urls: list[str],
        extract: Optional[list[str]] = None,
        timeout: int = 15000,
        use_browser: bool = False,
    ) -> list[ScrapeForgeResponse]:
        body = BatchScrapeRequest(
            urls=urls,
            extract=extract,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = self._client.post("/scrapeforge/batch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return [ScrapeForgeResponse.model_validate(r) for r in resp.json()]

    # --- Backwards-compatible aliases ---

    def search(self, query: str, **kwargs) -> SwiftSearchResponse:
        """Alias for swift_search (deprecated)."""
        return self.swift_search(query, **kwargs)

    def scrape(self, url: str, **kwargs) -> ScrapeForgeResponse:
        """Alias for scrape_forge (deprecated)."""
        return self.scrape_forge(url, **kwargs)

    def research(self, query: str, **kwargs) -> DeepDiveResponse:
        """Alias for deep_dive (deprecated)."""
        return self.deep_dive(query, **kwargs)

    # --- Utils ---

    def health(self) -> HealthResponse:
        resp = self._client.get("/health")
        raise_for_status(resp.status_code, resp.text)
        return HealthResponse.model_validate(resp.json())

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> "SearchHive":
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncSearchHive:
    """Asynchronous SearchHive API client."""

    def __init__(
        self,
        api_key: str,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 60.0,
    ) -> None:
        self._client = httpx.AsyncClient(
            base_url=base_url,
            headers={
                "Authorization": f"Bearer {api_key}",
                "User-Agent": USER_AGENT,
                "Content-Type": "application/json",
            },
            timeout=timeout,
        )

    # --- Branded methods ---

    async def swift_search(
        self,
        query: str,
        max_results: int = 10,
        auto_scrape_top: Optional[int] = None,
        include_contacts: bool = False,
        include_social: bool = False,
    ) -> SwiftSearchResponse:
        body = SwiftSearchRequest(
            query=query,
            max_results=max_results,
            auto_scrape_top=auto_scrape_top,
            include_contacts=include_contacts,
            include_social=include_social,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/swiftsearch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return SwiftSearchResponse.model_validate(resp.json())

    async def scrape_forge(
        self,
        url: str,
        extract: Optional[list[str]] = None,
        wait_for: Optional[str] = None,
        timeout: Optional[int] = None,
        use_browser: bool = False,
    ) -> ScrapeForgeResponse:
        body = ScrapeForgeRequest(
            url=url,
            extract=extract,
            wait_for=wait_for,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/scrapeforge", json=body)
        raise_for_status(resp.status_code, resp.text)
        return ScrapeForgeResponse.model_validate(resp.json())

    async def deep_dive(
        self,
        query: str,
        max_pages: int = 5,
        extract_content: bool = True,
        include_domains: Optional[list[str]] = None,
        exclude_domains: Optional[list[str]] = None,
    ) -> DeepDiveResponse:
        body = DeepDiveRequest(
            query=query,
            max_pages=max_pages,
            extract_content=extract_content,
            include_domains=include_domains,
            exclude_domains=exclude_domains,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/deepdive", json=body)
        raise_for_status(resp.status_code, resp.text)
        return DeepDiveResponse.model_validate(resp.json())

    async def batch_scrape(
        self,
        urls: list[str],
        extract: Optional[list[str]] = None,
        timeout: int = 15000,
        use_browser: bool = False,
    ) -> list[ScrapeForgeResponse]:
        body = BatchScrapeRequest(
            urls=urls,
            extract=extract,
            timeout=timeout,
            use_browser=use_browser,
        ).model_dump(exclude_none=True)
        resp = await self._client.post("/scrapeforge/batch", json=body)
        raise_for_status(resp.status_code, resp.text)
        return [ScrapeForgeResponse.model_validate(r) for r in resp.json()]

    # --- Backwards-compatible aliases ---

    async def search(self, query: str, **kwargs) -> SwiftSearchResponse:
        """Alias for swift_search (deprecated)."""
        return await self.swift_search(query, **kwargs)

    async def scrape(self, url: str, **kwargs) -> ScrapeForgeResponse:
        """Alias for scrape_forge (deprecated)."""
        return await self.scrape_forge(url, **kwargs)

    async def research(self, query: str, **kwargs) -> DeepDiveResponse:
        """Alias for deep_dive (deprecated)."""
        return await self.deep_dive(query, **kwargs)

    # --- Utils ---

    async def health(self) -> HealthResponse:
        resp = await self._client.get("/health")
        raise_for_status(resp.status_code, resp.text)
        return HealthResponse.model_validate(resp.json())

    async def close(self) -> None:
        await self._client.aclose()

    async def __aenter__(self) -> "AsyncSearchHive":
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
