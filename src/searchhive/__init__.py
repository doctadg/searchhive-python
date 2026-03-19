"""SearchHive Python SDK - SwiftSearch, ScrapeForge, DeepDive APIs."""

from .client import SearchHive, AsyncSearchHive
from .exceptions import SearchHiveError, RateLimitError, AuthenticationError
from .models import (
    # Branded models
    SwiftSearchRequest,
    SwiftSearchResponse,
    SearchResult,
    ScrapedContent,
    ContactInfo,
    SocialProfile,
    ScrapeForgeRequest,
    ScrapeForgeResponse,
    DeepDiveRequest,
    DeepDiveResponse,
    BatchScrapeRequest,
    HealthResponse,
    # Backwards-compatible aliases
    SearchRequest,
    SearchResponse,
    ScrapeRequest,
    ScrapeResponse,
    ResearchRequest,
    ResearchResponse,
)

__all__ = [
    "SearchHive",
    "AsyncSearchHive",
    "SearchHiveError",
    "RateLimitError",
    "AuthenticationError",
    "SwiftSearchRequest",
    "SwiftSearchResponse",
    "SearchResult",
    "ScrapedContent",
    "ContactInfo",
    "SocialProfile",
    "ScrapeForgeRequest",
    "ScrapeForgeResponse",
    "DeepDiveRequest",
    "DeepDiveResponse",
    "BatchScrapeRequest",
    "HealthResponse",
    # Backwards compat
    "SearchRequest",
    "SearchResponse",
    "ScrapeRequest",
    "ScrapeResponse",
    "ResearchRequest",
    "ResearchResponse",
]
__version__ = "0.2.0"
