# Problem: Write a program to count vowels in a string.
text = input("Enter a string: ").lower()
print(sum(1 for ch in text if ch in "aeiou"))
