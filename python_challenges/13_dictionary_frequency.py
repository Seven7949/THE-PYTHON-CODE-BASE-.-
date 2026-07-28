# Problem: Write a program to count the frequency of each character in a string.
text = input("Enter a string: ")
counts = {}
for ch in text:
    counts[ch] = counts.get(ch, 0) + 1
print(counts)
