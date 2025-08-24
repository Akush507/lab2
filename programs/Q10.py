# Write a Python function that accepts a sentence and returns a set of all unique vowels used.

def unique_vowels(sentence):
    vowels = set('aeiouAEIOU')  
    found = set()

    for ch in sentence:
        if ch in vowels:
            found.add(ch.lower())  

    return found

sentence = "Hello, how are you doing today?"
print(unique_vowels(sentence))



