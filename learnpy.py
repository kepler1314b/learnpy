import math

nums = [1, 1, 1, 4, 5]
candidate = nums[0]
vote = 0
for i in range(len(nums)):
    if vote == 0:
        candidate = nums[i]
    if nums[i] == candidate:
        vote += 1
    else:
        vote -= 1
print(candidate)

