# Problem: Write a program to check whether a number is prime.
n = int(input("Enter a number: "))
print(all(n % i != 0 for i in range(2, int(n ** 0.5) + 1)) and n > 1)
