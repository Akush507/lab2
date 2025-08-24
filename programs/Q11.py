# Given a list of numbers with duplicates, use a set to remove the duplicates. Then,
# convert it back to a sorted list and display the result.

numbers = [4, 2, 5, 2, 3, 4, 1, 5, 6]

unique_numbers = set(numbers)

sorted_numbers = sorted(unique_numbers)

print(sorted_numbers)
