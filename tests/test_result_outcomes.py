from git_platform_facade.core import (
    QueryAccessDenied,
    QueryError,
    QueryNotFound,
    QuerySuccess,
    QueryUnsupported,
)
from git_platform_facade.core.result_utils import (
    get_error_message,
    is_access_denied,
    is_error,
    is_not_found,
    is_success,
    is_unsupported,
)


def test_not_found_outcome_is_distinct() -> None:
    result = QueryNotFound("organization does not exist")
    assert is_not_found(result)
    assert not is_success(result)
    assert get_error_message(result) == "organization does not exist"


def test_access_denied_outcome_is_distinct() -> None:
    result = QueryAccessDenied("token lacks read:org")
    assert is_access_denied(result)
    assert not is_success(result)
    assert get_error_message(result) == "token lacks read:org"


def test_unsupported_outcome_is_distinct() -> None:
    result = QueryUnsupported("provider cannot list organizations for this auth mode")
    assert is_unsupported(result)
    assert not is_success(result)
    assert get_error_message(result) == "provider cannot list organizations for this auth mode"


def test_provider_error_outcome_is_distinct() -> None:
    result = QueryError("upstream timeout")
    assert is_error(result)
    assert not is_success(result)
    assert get_error_message(result) == "upstream timeout"


def test_success_outcome_is_distinct_from_failures() -> None:
    result = QuerySuccess([])
    assert is_success(result)
    assert not is_not_found(result)
    assert not is_access_denied(result)
    assert not is_unsupported(result)
    assert not is_error(result)
    assert get_error_message(result) is None
