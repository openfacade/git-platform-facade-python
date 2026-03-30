"""Core data models for git platform facade."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class PlatformIdentity:
    """Identifies the source platform and normalized identity of a resource."""

    platform: str  # e.g., "github", "gitee", "gitcode"
    provider_id: str  # Provider-specific identifier (internal or external)
    display_name: str  # Human-readable name


@dataclass
class NamespaceResource:
    """Canonical representation of a namespace-like resource (organization in our context)."""

    identity: PlatformIdentity
    """Source platform and identity tuple."""

    url: Optional[str] = None
    """Platform-specific resource URL if available."""

    description: Optional[str] = None
    """Organization description or profile information."""

    avatar_url: Optional[str] = None
    """Organization avatar/logo URL if available."""
