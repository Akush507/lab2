text = input("Enter text: ")

freq = {}

for ch in text:
    if ch.isalpha():  
        ch = ch.lower()  
        freq[ch] = freq.get(ch, 0) + 1

print("Character frequencies:")
for char, count in freq.items():
    print(f"{char}: {count}")