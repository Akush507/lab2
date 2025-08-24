# Create a set of random numbers. Add more numbers until the set has 10 unique
# elements. Also, remove the smallest and largest element.

import random
nums = set()

while len(nums)<10:
    nums.add(random.randint(1,100))

print(f"Original set (10 unique numbers): {nums}")

min_value = min(nums)
max_value = max(nums)

nums.remove(min_value)
nums.remove(max_value)
print(f"Set after removing smallest ({min_value}) and largest ({max_value}): {nums}")