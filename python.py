nums = [1, 3, 5, 6]
target = 4

index = 0

while index < len(nums) and nums[index] < target:
    index += 1

print(index)