x = [0,2,4,8,9]

y = x[1:4]
print(f"y: {y}")
# assignment is not a copy. Both x and y point to the same list. So when y cahnges, so does x.
x = y
print(f"x: {x}")
y.append(7)
print(f"up_y: {y}")
print(f"up_x: {x}")