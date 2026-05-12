"""Queue implementations using array-based and linked list-based structures."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")


class FixedSizeArrayQueue(Generic[T]):
    """A fixed-size queue backed by a circular array."""

    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be greater than 0")
        self._capacity = capacity
        self._items: list[Optional[T]] = [None] * capacity
        self._front = 0
        self._rear = 0
        self._size = 0

    def enqueue(self, element: T) -> None:
        if self._size == self._capacity:
            raise OverflowError("queue is full")
        self._items[self._rear] = element
        self._rear = (self._rear + 1) % self._capacity
        self._size += 1

    def dequeue(self) -> T:
        if self.isEmpty():
            raise IndexError("dequeue from empty queue")
        element = self._items[self._front]
        self._items[self._front] = None
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        assert element is not None
        return element

    def isEmpty(self) -> bool:
        return self._size == 0

    def peek(self) -> T:
        if self.isEmpty():
            raise IndexError("peek from empty queue")
        element = self._items[self._front]
        assert element is not None
        return element

    def __len__(self) -> int:
        return self._size


@dataclass
class _Node(Generic[T]):
    value: T
    next: Optional["_Node[T]"] = None


class LinkedListQueue(Generic[T]):
    """A queue backed by a singly linked list."""

    def __init__(self):
        self._head: Optional[_Node[T]] = None
        self._tail: Optional[_Node[T]] = None
        self._size = 0

    def enqueue(self, element: T) -> None:
        node = _Node(element)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self) -> T:
        if self.isEmpty():
            raise IndexError("dequeue from empty queue")
        assert self._head is not None
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    def isEmpty(self) -> bool:
        return self._size == 0

    def peek(self) -> T:
        if self.isEmpty():
            raise IndexError("peek from empty queue")
        assert self._head is not None
        return self._head.value

    def __len__(self) -> int:
        return self._size
