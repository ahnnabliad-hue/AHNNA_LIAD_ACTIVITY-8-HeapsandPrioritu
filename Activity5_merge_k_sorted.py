import random
from typing import List

def merge_k_sorted(arrays: List[List[int]]) -> List[int]:
    
    heap = MinHeap()
    next_pos = [0] * len(arrays)        

    for src, arr in enumerate(arrays):
        if arr:                         
            heap.insert((arr[0], src))
            next_pos[src] = 1

    merged: List[int] = []
    while heap.size() > 0:
        value, src = heap.extract()
        merged.append(value)
        if next_pos[src] < len(arrays[src]):
            heap.insert((arrays[src][next_pos[src]], src))
            next_pos[src] += 1
    return merged


if __name__ == "__main__":
    
    arrays = [[1, 5, 9], [2, 6], [0, 12]]
    result = merge_k_sorted(arrays)
    print("Merged:", result)
    assert result == [0, 1, 2, 5, 6, 9, 12]

    
    three = [[1, 4, 7, 10, 13], [2, 3], [5, 6, 8, 9, 11, 12]]
    merged = merge_k_sorted(three)
    assert merged == sorted(merged) and len(merged) == 13

    assert merge_k_sorted([]) == []                              
    assert merge_k_sorted([[], [], []]) == []                    
    assert merge_k_sorted([[3]]) == [3]                          
    assert merge_k_sorted([[], [1, 2], []]) == [1, 2]         
    assert merge_k_sorted([[1, 1, 2], [1, 2, 2]]) == [1, 1, 1, 2, 2, 2]  

    for _ in range(100):
        lists = [sorted(random.randint(-100, 100) for _ in range(random.randint(0, 30)))
                 for _ in range(random.randint(1, 6))]
        expected = sorted(x for lst in lists for x in lst)
        assert merge_k_sorted(lists) == expected

    print("All merge k sorted arrays tests passed.")