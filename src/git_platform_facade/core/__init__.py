"""Core facade interfaces and models for git platform abstraction."""

from .models import PlatformIdentity, NamespaceResource
from .result import QueryResult, QuerySuccess, QueryNotFound, QueryAccessDenied, QueryUnsupported, QueryError
from .organization import OrganizationQuery
from .facade import PlatformFacade

__all__ = [
    "PlatformIdentity",
    "NamespaceResource",
    "QueryResult",
    "QuerySuccess",
    "QueryNotFound",
    "QueryAccessDenied",
    "QueryUnsupported",
    "QueryError",
    "OrganizationQuery",
    "PlatformFacade",
]
