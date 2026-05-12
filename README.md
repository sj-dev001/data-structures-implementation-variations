# Data Structures Implementation Variations

This project implements two queue variations and two priority queue variations to compare implementation trade-offs.

## Implementations

### Queues

- **Fixed-size array queue**: backed by a circular array.
  - `enqueue(element)`
  - `dequeue()`
  - `isEmpty()`
  - `peek()`
- **Linked list queue**: backed by a singly linked list.
  - `enqueue(element)`
  - `dequeue()`
  - `isEmpty()`
  - `peek()`

### Priority Queues

- **Min-heap priority queue**: backed by a binary min-heap.
  - `insert(element)`
  - `extractMin()`
  - `peekMin()`
  - `isEmpty()`
- **Ordered array priority queue**: backed by an array kept in sorted order.
  - `insert(element)`
  - `extractMin()`
  - `peekMin()`
  - `isEmpty()`

## Priority item format

Priority queues use the `PriorityItem` container:

- `priority`: smaller numbers represent higher priority
- `value`: the stored payload

Example:

```python
from data_structures import PriorityItem

item = PriorityItem(priority=1, value="urgent task")
```

## Complexity overview

| Structure | enqueue / insert | dequeue / extractMin | peek | Notes |
| --- | --- | --- | --- | --- |
| Fixed-size array queue | $O(1)$ | $O(1)$ | $O(1)$ | Uses a circular buffer |
| Linked list queue | $O(1)$ | $O(1)$ | $O(1)$ | Grows dynamically |
| Min-heap priority queue | $O(\log n)$ | $O(\log n)$ | $O(1)$ | Efficient for repeated min extraction |
| Ordered array priority queue | $O(n)$ | $O(1)$ | $O(1)$ | Efficient if reads dominate inserts |

## Usage examples

```python
from data_structures import (
    FixedSizeArrayQueue,
    LinkedListQueue,
    MinHeapPriorityQueue,
    OrderedArrayPriorityQueue,
    PriorityItem,
)

array_queue = FixedSizeArrayQueue[int](3)
array_queue.enqueue(10)
array_queue.enqueue(20)
print(array_queue.peek())
print(array_queue.dequeue())

linked_queue = LinkedListQueue[str]()
linked_queue.enqueue("a")
linked_queue.enqueue("b")
print(linked_queue.dequeue())

heap_pq = MinHeapPriorityQueue[str]()
heap_pq.insert(PriorityItem(5, "low"))
heap_pq.insert(PriorityItem(1, "high"))
print(heap_pq.peekMin())
print(heap_pq.extractMin())

ordered_pq = OrderedArrayPriorityQueue[str]()
ordered_pq.insert(PriorityItem(2, "medium"))
ordered_pq.insert(PriorityItem(1, "urgent"))
print(ordered_pq.extractMin())
```

## Edge cases handled

- Dequeueing from an empty queue raises an error.
- Extracting the minimum from an empty priority queue raises an error.
- Inserting into a full fixed-size queue raises an error.
- Peeking into an empty structure raises an error.

## Files

- [data_structures/queues.py](data_structures/queues.py)
- [data_structures/priority_queues.py](data_structures/priority_queues.py)
- [data_structures/__init__.py](data_structures/__init__.py)
