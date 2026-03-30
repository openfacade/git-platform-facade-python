"""Organization query interface for read-only operations."""

from abc import ABC, abstractmethod
from typing import Optional
from .result import QueryResult


class OrganizationQuery(ABC):
    """Interface for read-only organization query operations across platforms."""

    @abstractmethod
    async def get_by_identity(self, organization_id: str) -> QueryResult:
        """Fetch an organization by its platform-recognized identity.

        Args:
            organization_id: The platform-specific organization identifier.

        Returns:
            QueryResult: One of QuerySuccess (containing NamespaceResource),
                         QueryNotFound, QueryAccessDenied, QueryUnsupported, or QueryError.
        """
        pass

    @abstractmethod
    async def list_visible_organizations(self, page: Optional[int] = None, per_page: Optional[int] = None) -> QueryResult:
        """List organizations visible to the current access context.

        Args:
            page: Optional pagination page number (1-based, provider-specific).
            per_page: Optional items per page (provider-specific).

        Returns:
            QueryResult: One of QuerySuccess (containing list of NamespaceResource),
                         QueryAccessDenied, QueryUnsupported, or QueryError.
        """
        pass
