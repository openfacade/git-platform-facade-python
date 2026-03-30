"""Query result types that distinguish different outcome modes."""

from typing import Union, Optional
from .models import NamespaceResource


class QueryResult:
    """Base class for all query result types."""

    pass


class QuerySuccess(QueryResult):
    """Query succeeded and returned one or more results."""

    def __init__(self, data: Union[NamespaceResource, list[NamespaceResource]]):
        self.data = data if isinstance(data, list) else [data]

    def __repr__(self) -> str:
        return f"QuerySuccess(items={len(self.data)})"


class QueryNotFound(QueryResult):
    """Queried entity does not exist on the platform."""

    def __init__(self, message: str = "Resource not found"):
        self.message = message

    def __repr__(self) -> str:
        return f"QueryNotFound({self.message!r})"


class QueryAccessDenied(QueryResult):
    """Access is restricted due to permissions or authentication."""

    def __init__(self, message: str = "Access denied"):
        self.message = message

    def __repr__(self) -> str:
        return f"QueryAccessDenied({self.message!r})"


class QueryUnsupported(QueryResult):
    """The query operation is not supported by this provider."""

    def __init__(self, message: str = "Operation not supported"):
        self.message = message

    def __repr__(self) -> str:
        return f"QueryUnsupported({self.message!r})"


class QueryError(QueryResult):
    """Provider returned an error during query execution."""

    def __init__(self, message: str, original_error: Optional[Exception] = None):
        self.message = message
        self.original_error = original_error

    def __repr__(self) -> str:
        return f"QueryError({self.message!r})"


# Type alias for any query result
AnyQueryResult = Union[QuerySuccess, QueryNotFound, QueryAccessDenied, QueryUnsupported, QueryError]
