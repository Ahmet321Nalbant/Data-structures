import sys

a = []
for i in range(70):
    cap = (sys.getsizeof(a) - 56) // 8
    print(f"Uzunluk: {len(a)}, Kapasite: {cap}")
    a.append(i)