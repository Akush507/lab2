# Write a program to input n numbers and store them in a list. Then perform the following
# operations: i) Using built in functions ii) without using built-in functions:
# a. Find the maximum and minimum number
# b. Sort the list in ascending order
# c. Remove duplicate elements


#using builtin function
r = int(input("enter range of list"))
li1 = []
for i in range(r):
    num = int(input(f"enter {i+1} items of the list: "))
    li1.append(num)
print(f"The smallest item of the list is {min(li1)}")
print(f"The largest item of the list is {max(li1)}")

li1.sort()
print(f"The sorted list in ascending order is {li1}")

unique_li = list(set(li1))
print(f"The unique list  is {unique_li}")

#without using builtin function
li2 = li1.copy()

max_val = li2[0]
min_val = li2[0]

for i in li2:
    if i<min_val:
        min_val = i
    elif i>max_val:
        max_val = i
print(f"The smallest item of the list is {min_val}")
print(f"The largest item of the list is {max_val}")

for i in range(len(li2)):
    for j in range(0, len(li2) - i - 1):
        if li2[j] > li2[j + 1]:
            li2[j], li2[j + 1] = li2[j + 1], li2[j]
print(f"The sorted list in ascending order is {li2}")

unique_list = []
for item in li2:
    found = False
    for u in unique_list:
        if item == u:
            found = True
            break 
    if found == False:
        unique_list.append(item)
print(f"The unique list  is {unique_list}")
