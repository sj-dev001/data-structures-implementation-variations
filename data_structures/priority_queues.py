"""Priority queue implementations using a min-heap and an ordered array."""

from __future__ import annotations

from dataclasses import dataclass
from heapq import heappop, heappush
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


@dataclass(order=True)
class PriorityItem(Generic[T]):
    """Container for values stored in a priority queue."""

    priority: int
    value: T


class MinHeapPriorityQueue(Generic[T]):
    """Priority queue backed by a min-heap."""

    def __init__(self):
        self._items: list[PriorityItem[T]] = []

    def insert(self, element: PriorityItem[T]) -> None:
        heappush(self._items, element)

    def extractMin(self) -> PriorityItem[T]:
        if self.isEmpty():
            raise IndexError("extractMin from empty priority queue")
        return heappop(self._items)

    def peekMin(self) -> PriorityItem[T]:
        if self.isEmpty():
            raise IndexError("peekMin from empty priority queue")
        return self._items[0]

    def isEmpty(self) -> bool:
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)


class OrderedArrayPriorityQueue(Generic[T]):
    """Priority queue backed by an array kept in ascending priority order."""

    def __init__(self):
        self._items: list[PriorityItem[T]] = []

    def insert(self, element: PriorityItem[T]) -> None:
        index = 0
        while index < len(self._items) and self._items[index].priority <= element.priority:
            index += 1
        self._items.insert(index, element)

    def extractMin(self) -> PriorityItem[T]:
        if self.isEmpty():
            raise IndexError("extractMin from empty priority queue")
        return self._items.pop(0)

    def peekMin(self) -> PriorityItem[T]:
        if self.isEmpty():
            raise IndexError("peekMin from empty priority queue")
        return self._items[0]

    def isEmpty(self) -> bool:
        return len(self._items) == 0

    def __len__(self) -> int:
        return len(self._items)
