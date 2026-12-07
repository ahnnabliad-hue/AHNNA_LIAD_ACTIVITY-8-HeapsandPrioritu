import random
from typing import Any, List


class MaxHeap:
    """Array-based max-heap (largest element at index 0)."""

    def __init__(self) -> None:
        self.h: List[Any] = []

    def size(self) -> int:
        """Number of elements in the heap. O(1)."""
        return len(self.h)

    def is_empty(self) -> bool:
        return len(self.h) == 0

    def peek(self) -> Any:
        """Return the maximum without removing it. O(1)."""
        if not self.h:
            raise IndexError("peek from an empty heap")
        return self.h[0]

    def insert(self, value: Any) -> None:
        """Append the value, then sift it up. O(log n)."""
        self.h.append(value)
        self._sift_up(len(self.h) - 1)

    def extract(self) -> Any:
        """Remove and return the maximum. O(log n)."""
        if not self.h:
            raise IndexError("extract from an empty heap")
        max_val = self.h[0]
        last = self.h.pop()
        if self.h:
            self.h[0] = last
            self._sift_down(0)
        return max_val

    def _sift_up(self, i: int) -> None:
        while i > 0:
            p = (i - 1) // 2
            if self.h[p] >= self.h[i]:   # parent already >= child
                break
            self.h[p], self.h[i] = self.h[i], self.h[p]
            i = p

    def _sift_down(self, i: int) -> None:
        n = len(self.h)
        while True:
            lg, l, r = i, 2 * i + 1, 2 * i + 2
            if l < n and self.h[l] > self.h[lg]:
                lg = l
            if r < n and self.h[r] > self.h[lg]:
                lg = r
            if lg == i:
                break
            self.h[i], self.h[lg] = self.h[lg], self.h[i]
            i = lg


def drain(heap: Any) -> List[Any]:
    """Extract everything from a heap and return the values in order."""
    out = []
    while heap.size() > 0:
        out.append(heap.extract())
    return out


if __name__ == "__main__":
    heap = MaxHeap()
    for value in [5, 9, 11, 14, 19, 17, 18, 13]:
        heap.insert(value)
    result = drain(heap)
    print("Extract order:", result)
    assert result == [19, 18, 17, 14, 13, 11, 9, 5]

    empty = MaxHeap()
    assert empty.size() == 0
    for operation in (empty.peek, empty.extract):
        try:
            operation()
            raise AssertionError("expected IndexError")
        except IndexError:
            pass

    single = MaxHeap()
    single.insert(42)
    assert single.peek() == 42 and single.size() == 1
    assert single.extract() == 42 and single.size() == 0

    dup = MaxHeap()
    for value in [3, 1, 3, 1, 2, 2]:
        dup.insert(value)
    assert drain(dup) == [3, 3, 2, 2, 1, 1]

    data = [random.randint(-100, 100) for _ in range(200)]
    big = MaxHeap()
    for value in data:
        big.insert(value)
    assert drain(big) == sorted(data, reverse=True)

    print("All MaxHeap tests passed.")