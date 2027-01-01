# Second largest Element in an array.
arr = [1,2,4,7,7,5]
largest = arr[0]
slargest = -1

for i in arr:
    if i > largest:
        largest = i

for i in arr:
    if i > slargest and i != largest:
        slargest = i
print("Second Largest:- ", slargest)                