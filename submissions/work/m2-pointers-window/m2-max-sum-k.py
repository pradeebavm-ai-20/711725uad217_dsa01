def max_sum_subarray(nums, k):
    # 1. Sum the first k items.
    # 2. Slide: add the new item, drop the old one, keep the best.
  window_sum = sum(nums[:k])
  max_sum = window_sum

  for i in range(k, len(nums)):

    window_sum = window_sum - nums[i-k] + nums[i]

    max_sum = max(max_sum, window_sum)


  return max_sum


print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
print(max_sum_subarray([2, 3, 4, 1, 5], 2))
