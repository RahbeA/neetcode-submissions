import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    rev_heap = []
    result = []

    for num in nums:
        pair = (-num, num)
        heapq.heappush(rev_heap, pair)
        
    while rev_heap:
        pair = heapq.heappop(rev_heap)
        number = pair[1]
        result.append(number)
    
    return result



# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
