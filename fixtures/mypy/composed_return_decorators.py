from collections.abc import (
    Iterator,
)
from typing import (
    TYPE_CHECKING,
    TypeVar,
)

from typing_extensions import (
    assert_type,
)

from eth_utils import (
    flatten_return,
    reversed_return,
    sort_return,
)

T = TypeVar("T")


@flatten_return
def groups(n: int, *, suffix: str) -> Iterator[list[str]]:
    yield [suffix] * n


@reversed_return
def reverse(value: T) -> Iterator[T]:
    yield value


@sort_return
def ordered(n: int) -> Iterator[int]:
    yield from range(n)


def not_nested() -> Iterator[int]:
    yield 1


def not_orderable() -> Iterator[object]:
    yield object()


if TYPE_CHECKING:
    assert_type(groups(2, suffix="x"), tuple[str, ...])
    assert_type(reverse(2), tuple[int, ...])
    assert_type(reverse("x"), tuple[str, ...])
    assert_type(ordered(2), tuple[int, ...])
    groups("wrong", suffix="x")  # type: ignore[arg-type]
    groups(2)  # type: ignore[call-arg]
    reverse()  # type: ignore[call-arg]
    ordered("wrong")  # type: ignore[arg-type]
    flatten_return(not_nested)  # type: ignore[arg-type]
    sort_return(not_orderable)  # type: ignore[type-var]
