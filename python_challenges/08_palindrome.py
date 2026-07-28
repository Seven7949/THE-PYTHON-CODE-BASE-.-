# Problem: Write a program to check whether a string is a palindrome.
text = input("Enter a string: ").lower()
print(text == text[::-1])
