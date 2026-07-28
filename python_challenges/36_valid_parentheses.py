# Problem: Check whether a string of parentheses is valid.
def is_valid(s):
    stack = []
    pairs = {")": "(", "}": "{", "\]": "["}
    for ch in s:
        if ch in pairs.values():
            stack.append(ch)
        elif stack and pairs[ch] == stack[-1]:
            stack.pop()
        else:
            return False
    return not stack
print(is_valid("(){}[]"))
