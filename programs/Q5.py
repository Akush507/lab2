# Write a Python function that accepts a list and returns a new list containing only the
# elements at even indexes and those that are prime numbers.

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def filter_even_index_and_primes(lst):
    result = []
    for i, num in enumerate(lst):
        if i % 2 == 0 or is_prime(num):
            result.append(num)
    return result

# Example usage
input_list = list(map(int, input("Enter list elements: ").split()))
filtered = filter_even_index_and_primes(input_list)
print("Filtered list (even indexes or prime numbers):", filtered)

