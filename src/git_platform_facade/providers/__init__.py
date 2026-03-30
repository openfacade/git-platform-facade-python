"""Provider adapter implementations for organization queries."""

from .github import GitHubOrganizationQuery
from .gitee import GiteeOrganizationQuery
from .gitcode import GitCodeOrganizationQuery

__all__ = [
    "GitHubOrganizationQuery",
    "GiteeOrganizationQuery",
    "GitCodeOrganizationQuery",
]
