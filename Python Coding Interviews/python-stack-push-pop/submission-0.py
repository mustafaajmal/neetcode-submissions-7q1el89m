from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    new_stack = []

    while arr:
        new_stack.append(arr[-1])
        arr.pop()
    
    return new_stack


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
