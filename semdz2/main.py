def max_sum_subarray(nums, k):
    if len(nums) < k:
        return None

    window_sum = sum(nums[:k])
    max_sum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        if window_sum > max_sum:
            max_sum = window_sum

    return max_sum

def min_subarray_len(target, nums):
    left = 0
    current_sum = 0
    min_length = float('inf')  

    for right in range(len(nums)):
        current_sum += nums[right]

        while current_sum >= target:
            min_length = min(min_length, right - left + 1)
            current_sum -= nums[left]
            left += 1

    return min_length if min_length != float('inf') else 0

def two_sum_sorted(nums, target):
    left = 0
    right = len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]
        
        if current_sum == target:
            return [left + 1, right + 1]
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return [] 

if __name__ == "__main__":
    nums = [2, 1, 5, 1, 3, 2]
    k = 3
    print(f"Задача 1.1: {max_sum_subarray(nums, k)}") 
    
    nums = [2, 3, 1, 2, 4, 3]
    target = 7
    print(f"Задача 1.2: {min_subarray_len(target, nums)}")
    
    nums = [2, 7, 11, 15]
    target = 9
    print(f"Задача 1.3: {two_sum_sorted(nums, target)}") 