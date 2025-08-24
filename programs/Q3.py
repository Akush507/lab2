# Create a program that reads a sentence from the user and stores each word as an
# element of a list. Then count the frequency of each word using only lists.

sentence = input("enter your sentence: ").split()
unique =[]
count = []

for word in sentence:
    if word in unique:
        index = unique.index(word)
        count[index] += 1
    else:
        unique.append(word)
        count.append(1)
print(f"your sentence is{sentence}")
print(f"The list of unique word {unique}")
print(f"the count of word is {count}")