from solutions import second_largest

nums=[8,4,8,6]
wrong=sorted(nums)[-2]
fixed=second_largest(nums)

print("Input:",nums)
print("Sorted list:",sorted(nums))
print("Before removing duplicates:",wrong)
print("Distinct values:",sorted(set(nums)))
print("Second largest distinct value:",fixed)
assert wrong==8 and fixed==6
print("PASS - repeated maximum handled")
