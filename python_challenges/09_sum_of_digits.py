# Problem: Write a program to find the sum of digits of a number.
n = input("Enter a number: ")
print(sum(int(ch) for ch in n if ch.isdigit()))
