"""Utilities for working with query results."""

from typing import Callable, Optional, TypeVar

from .result import (
    QueryResult,
    QuerySuccess,
    QueryNotFound,
    QueryAccessDenied,
    QueryUnsupported,
    QueryError,
)

T = TypeVar("T")


def is_success(result: QueryResult) -> bool:
    """Check if result is a success."""
    return isinstance(result, QuerySuccess)


def is_not_found(result: QueryResult) -> bool:
    """Check if result indicates resource not found."""
    return isinstance(result, QueryNotFound)


def is_access_denied(result: QueryResult) -> bool:
    """Check if result indicates access denied."""
    return isinstance(result, QueryAccessDenied)


def is_unsupported(result: QueryResult) -> bool:
    """Check if result indicates operation is unsupported."""
    return isinstance(result, QueryUnsupported)


def is_error(result: QueryResult) -> bool:
    """Check if result indicates a provider error."""
    return isinstance(result, QueryError)


def on_success(result: QueryResult, handler: Callable[[QuerySuccess], T]) -> Optional[T]:
    """Execute handler if result is success.

    Args:
        result: The query result.
        handler: Function to execute if result is QuerySuccess.

    Returns:
        Result of handler if success, None otherwise.
    """
    if isinstance(result, QuerySuccess):
        return handler(result)
    return None


def on_error(result: QueryResult, handler: Callable[[QueryResult], T]) -> Optional[T]:
    """Execute handler if result is not success.

    Args:
        result: The query result.
        handler: Function to execute for any failure result type.

    Returns:
        Result of handler if error, None otherwise.
    """
    if not isinstance(result, QuerySuccess):
        return handler(result)
    return None


def get_error_message(result: QueryResult) -> Optional[str]:
    """Extract error message from result if applicable.

    Args:
        result: The query result.

    Returns:
        Error message for failure results, None for success.
    """
    if isinstance(result, QueryNotFound):
        return result.message
    if isinstance(result, QueryAccessDenied):
        return result.message
    if isinstance(result, QueryUnsupported):
        return result.message
    if isinstance(result, QueryError):
        return result.message
    return None
