import asyncio

from git_platform_facade.core import PlatformFacade, QuerySuccess
from git_platform_facade.providers import (
    GitCodeOrganizationQuery,
    GiteeOrganizationQuery,
    GitHubOrganizationQuery,
)


def _run(coro):
    return asyncio.run(coro)


def test_get_by_identity_success_across_providers() -> None:
    cases = [
        (GitHubOrganizationQuery(), "acme", "github"),
        (GiteeOrganizationQuery(), "acme-cn", "gitee"),
        (GitCodeOrganizationQuery(), "acme-team", "gitcode"),
    ]

    for provider, org_id, platform in cases:
        result = _run(provider.get_by_identity(org_id))
        assert isinstance(result, QuerySuccess)
        assert len(result.data) == 1
        resource = result.data[0]
        assert resource.identity.platform == platform
        assert resource.identity.provider_id == org_id
        assert resource.identity.display_name == org_id


def test_list_visible_organizations_success_across_providers() -> None:
    providers = [
        GitHubOrganizationQuery(),
        GiteeOrganizationQuery(),
        GitCodeOrganizationQuery(),
    ]

    for provider in providers:
        result = _run(provider.list_visible_organizations(page=1, per_page=20))
        assert isinstance(result, QuerySuccess)
        assert isinstance(result.data, list)


def test_facade_organization_surface_does_not_imply_repositories() -> None:
    facade = PlatformFacade(GitHubOrganizationQuery())

    get_result = _run(facade.get_organization("acme"))
    assert isinstance(get_result, QuerySuccess)
    resource = get_result.data[0]

    # Contract guard: organization query returns namespace-level data only.
    assert not hasattr(resource, "repositories")
    assert not hasattr(resource, "repository_count")

    list_result = _run(facade.list_organizations())
    assert isinstance(list_result, QuerySuccess)
