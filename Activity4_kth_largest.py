import random

from typing import List


def kth_largest(nums: List[int], k: int) -> int:
  
    if k < 1 or k > len(nums):
        raise ValueError("k must satisfy 1 <= k <= len(nums)")

    heap = MinHeap()
    for x in nums:
        if heap.size() < k:
            heap.insert(x)
        elif x > heap.peek():
            heap.extract()
            heap.insert(x)
    return heap.peek()


if __name__ == "__main__":
   
    nums = [7, 2, 9, 4, 15, 6]
    print("3rd largest of", nums, "=", kth_largest(nums, 3))
    assert kth_largest(nums, 3) == 7

    
    assert kth_largest([5], 1) == 5
    assert kth_largest([4, 4, 4, 4], 2) == 4
    assert kth_largest([3, 1, 3, 2, 2], 2) == 3

    for args in (([], 1), ([1, 2, 3], 0), ([1, 2, 3], 4)):
        try:
            kth_largest(*args)
            raise AssertionError("expected ValueError")
        except ValueError:
            pass

    
    for _ in range(200):
        data = [random.randint(-50, 50) for _ in range(random.randint(1, 60))]
        k = random.randint(1, len(data))
        assert kth_largest(data, k) == sorted(data, reverse=True)[k - 1]

    print("All kth largest tests passed.")