def two_sums(nums, target):
    seen = {}
    for index, number in enumerate(nums): # enumerate gives both index and value
        need = target - number
        if need in seen:
            return seen[need], index
        seen[number] = index

print(two_sums([2,7,9,12], 9))
