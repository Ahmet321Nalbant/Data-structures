def h(word):
    total = sum(ord(ch) for ch in word)
    return total % 8
print(h("grape"))