def is_balanced(text):
    stack = []
    pairs = {")": "(", "]": "[", "}": "{"}
    for ch in text:
        if ch in "({[":
            stack.append(ch)
        elif ch in pairs:
           if not stack or stack.pop() != pairs[ch]:
               return False
    return len(stack) == 0 # Returns true only if the stack is empty after the loop 
print(is_balanced("[]{}"))
print(is_balanced("[{]}"))