# Problem: Write a program to print the first n Fibonacci numbers.
n = int(input("Enter n: "))
a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b
