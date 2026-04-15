# Pattern 1: Triangle
n = 5
for i in range(1, n + 1):
    print("*" * i)

print()

# Pattern 2: Reverse Triangle
for i in range(n, 0, -1):
    print("*" * i)

print()

# Pattern 3: Pyramid
for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (2 * i - 1))