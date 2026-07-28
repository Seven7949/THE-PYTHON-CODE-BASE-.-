# Problem: Implement linear search on a list.
def linear_search(arr, target):
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1
print(linear_search([2, 4, 6, 8], 6))
