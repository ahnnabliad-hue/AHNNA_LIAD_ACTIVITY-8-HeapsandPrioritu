import random
from typing import Any, List


class MinHeap:
    """Array-based min-heap (smallest element at index 0)."""

    def __init__(self) -> None:
        self.h: List[Any] = []

    def size(self) -> int:
        """Number of elements in the heap. O(1)."""
        return len(self.h)

    def is_empty(self) -> bool:
        return len(self.h) == 0

    def peek(self) -> Any:
        """Return the minimum without removing it. O(1)."""
        if not self.h:
            raise IndexError("peek from an empty heap")
        return self.h[0]

    def insert(self, value: Any) -> None:
        """Append the value, then sift it up. O(log n)."""
        self.h.append(value)
        self._sift_up(len(self.h) - 1)

    def extract(self) -> Any:
        """Remove and return the minimum. O(log n)."""
        if not self.h:
            raise IndexError("extract from an empty heap")
        min_val = self.h[0]
        last = self.h.pop()
        if self.h:                      # heap not empty after pop
            self.h[0] = last
            self._sift_down(0)
        return min_val

    def _sift_up(self, i: int) -> None:
        while i > 0:
            p = (i - 1) // 2
            if self.h[p] <= self.h[i]:
                break
            self.h[p], self.h[i] = self.h[i], self.h[p]
            i = p

    def _sift_down(self, i: int) -> None:
        n = len(self.h)
        while True:
            s, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.h[l] < self.h[s]:
                s = l
            if r < n and self.h[r] < self.h[s]:
                s = r
            if s == i:
                break
            self.h[i], self.h[s] = self.h[s], self.h[i]
            i = s


def drain(heap: Any) -> List[Any]:
    """Extract everything from a heap and return the values in order."""
    out = []
    while heap.size() > 0:
        out.append(heap.extract())
    return out


if __name__ == "__main__":
    # Required case from the activity
    heap = MinHeap()
    for value in [5, 9, 11, 14, 19, 17, 18, 13]:
        heap.insert(value)
    result = drain(heap)
    print("Extract order:", result)
    assert result == [5, 9, 11, 13, 14, 17, 18, 19]

    # Empty structure
    empty = MinHeap()
    assert empty.size() == 0
    for operation in (empty.peek, empty.extract):
        try:
            operation()
            raise AssertionError("expected IndexError")
        except IndexError:
            pass

    # Single element
    single = MinHeap()
    single.insert(42)
    assert single.peek() == 42 and single.size() == 1
    assert single.extract() == 42 and single.size() == 0

    # Duplicates
    dup = MinHeap()
    for value in [3, 1, 3, 1, 2, 2]:
        dup.insert(value)
    assert drain(dup) == [1, 1, 2, 2, 3, 3]

    # Longer random sequence
    data = [random.randint(-100, 100) for _ in range(200)]
    big = MinHeap()
    for value in data:
        big.insert(value)
    assert big.size() == 200
    assert drain(big) == sorted(data)

    print("All MinHeap tests passed.")