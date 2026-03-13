#Brute force
def two_Sum(arr, target):
    for i in range(len(arr)):
        for j in range(len(arr)):
            if arr[i] + arr[j] == target:
                return [i, j]
    return []        


#Sorting + 2 pointers
def TwoSum(arr, target):
    indexed_nums = [(num, i) for i, num in enumerate(arr)]
    indexed_nums.sort()

    left, right = 0, len(indexed_nums) - 1

    while left < right:
        current_sum = indexed_nums[left][0] + indexed_nums[right][0]
        if current_sum == target:
            return [indexed_nums[left][1], indexed_nums[right][1]]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return [] 

nums = [5, 3, 11, 15, 2, 8]
value = 20

print(two_Sum(nums, value)) # Brute force
print(TwoSum(nums, value)) # Sorted
