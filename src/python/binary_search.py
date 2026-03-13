# Iterative binary search
def binary_search(arr, target):
    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        guess = arr[mid]

        if guess == target:
            return mid
        elif guess > target:
            right = mid - 1
        else:
            left = mid + 1
    return -1

nums = [-1, 0, 3, 5, 9, 12]
value = -1

# Expected output: 4
result = binary_search(nums, value)
print(result)
        


