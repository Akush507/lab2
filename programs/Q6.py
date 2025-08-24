# Write a program to create a tuple of n numbers, then find:
# a. The average of the numbers
# b. The median
# c. The mode (without using libraries)

my_tuple = tuple(map(int, input("Enter number seprated by space: ").split()))
sum = 0
for items in my_tuple:
    sum = sum+items
av = sum/len(my_tuple)
print(f"average: {av}")

ind = len(my_tuple)
if ind%2== 0:
  ind = ind//2
  med = (my_tuple[ind]+my_tuple[ind-1])/2
  print(f"median: {med}")

else:
   ind = ind//2
   med = my_tuple[ind]
   print(f"median: {med}")

unique =[]
count =[]
for items in my_tuple:
    if items in unique:
        index = unique.index(items)
        count[index] +=1
    else:
       unique.append(items)
       count.append(1)
print(f"unique items: {unique}")
print(f"frequency: {count}")

mode_ind = count.index(max(count))
print(f"mode: {unique[mode_ind]} frequency: {max(count)}")