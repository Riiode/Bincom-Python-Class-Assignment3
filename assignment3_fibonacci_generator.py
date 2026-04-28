def fibonacci_generator(n):
    """Generator that yields Fibonacci numbers up to the nth term."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

# Get user input
n = int(input("How many Fibonacci numbers would you like to generate? "))

print(f"First {n} Fibonacci numbers:")
for num in fibonacci_generator(n):
    print(num, end=" ")
print()

# As a list
fib_list = list(fibonacci_generator(n))
print(f"\nFirst {n} as a list: {fib_list}")
