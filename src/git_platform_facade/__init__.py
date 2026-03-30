"""Unified git platform facade package."""

from .core import (
    PlatformFacade,
    PlatformIdentity,
    NamespaceResource,
    QueryResult,
    QuerySuccess,
    QueryNotFound,
    QueryAccessDenied,
    QueryUnsupported,
    QueryError,
    OrganizationQuery,
)

__all__ = [
    "PlatformFacade",
    "PlatformIdentity",
    "NamespaceResource",
    "QueryResult",
    "QuerySuccess",
    "QueryNotFound",
    "QueryAccessDenied",
    "QueryUnsupported",
    "QueryError",
    "OrganizationQuery",
]
