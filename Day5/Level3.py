'''
Find the missing number from a list containing numbers from 1 to N.
Example:
nums = [1, 2, 3, 5, 6]
# Output: 4

n=[1, 2, 3, 5, 6]
for i in range(min(n),max(n)):
    if i not in n:
        print(i)


Find pairs whose sum equals a target.
Example:
nums = [2, 7, 11, 15]
target = 9
# Output: (2, 7)

nums = list(map(int,input().split()))
target=int(input())
for i in range(len(nums)):
    for j in range(i+1,len(nums)):
        if nums[i]+nums[j]==target:
            print((nums[i],nums[j]))


Find the maximum sum of a contiguous subarray (Kadane's Algorithm).
Example:
nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# Output: 6
# Subarray: [4, -1, 2, 1]

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

current_sum = 0
max_sum = nums[0]

for i in nums:
    current_sum = max(i, current_sum + i)
    max_sum = max(max_sum, current_sum)
print(max_sum)

'''
