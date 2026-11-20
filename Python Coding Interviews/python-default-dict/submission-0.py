from collections import defaultdict
from typing import List, Dict


def count_chars(s: str) -> Dict[str, int]:
    sl = list(s)
    word = defaultdict(int)

    for w in sl:
        word[w] += 1
    return word 

def nested_list_to_dict(nums: List[List[int]]) -> Dict[int, List[int]]:
    nlist = defaultdict(list)

    for l in nums:
        for i in range(len(l)):
            if i != 0:
                nlist[l[0]].append(l[i])

    return nlist 

# do not modify below this line
print(count_chars("hello"))
print(count_chars("helloworld"))
print(count_chars("areallylongstringwhyareyoureadingthishahalol"))

print(nested_list_to_dict([[1, 2, 3], [4, 5, 6], [1, 4]]))
print(nested_list_to_dict([[1, 2, 3, 4], [4, 5, 6, 7], [1, 4, 5, 6]]))
print(nested_list_to_dict([[5, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]]))
print(nested_list_to_dict([[3, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8]]))
