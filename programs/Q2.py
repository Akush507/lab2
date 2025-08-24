# Given two lists of integers, write a program to merge them into a single list and then
# remove the elements that are common in both.

li1 = list(map(int, input("enter number seprated by space: ").split()))
li2 = list(map(int, input("enter number seprated by space:").split()))

merge = []
for i in li1:
    merge.append(i)
for i in li2:
    merge.append(i)

print(f"{li1} + {li2} = {merge}")

common = []
for items in li1:
    if items in li2 and items not in common:
        common.append(items)
result =[]
for items in merge:
    if items not in common:
        result.append(items)

print(f"merged list with common element removed is: {result}")
