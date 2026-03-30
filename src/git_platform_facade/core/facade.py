"""Main facade for unified platform access."""

from typing import Optional
from .organization import OrganizationQuery
from .result import QueryResult


class PlatformFacade:
    """Unified facade for accessing git platform capabilities across providers."""

    def __init__(self, organization_query: OrganizationQuery):
        """Initialize facade with provider implementation.

        Args:
            organization_query: Implementation of organization query interface.
        """
        self._organization_query = organization_query

    async def get_organization(self, organization_id: str) -> QueryResult:
        """Get an organization by its platform identity.

        This is a read-only operation that retrieves organization information
        without implying repository access or enumeration.

        Args:
            organization_id: The platform-recognized organization identifier.

        Returns:
            QueryResult: QuerySuccess with NamespaceResource, or one of the failure modes
                        (QueryNotFound, QueryAccessDenied, QueryUnsupported, QueryError).
        """
        return await self._organization_query.get_by_identity(organization_id)

    async def list_organizations(self, page: Optional[int] = None, per_page: Optional[int] = None) -> QueryResult:
        """List organizations visible to the current access context.

        This is a read-only operation that lists organization-level entities
        without implying repository enumeration or repository metadata.

        Args:
            page: Optional pagination page number (1-based, provider-specific).
            per_page: Optional items per page (provider-specific).

        Returns:
            QueryResult: QuerySuccess with list of NamespaceResource, or one of the failure modes
                        (QueryAccessDenied, QueryUnsupported, QueryError).
        """
        return await self._organization_query.list_visible_organizations(page, per_page)
