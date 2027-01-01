# Second largest Element when the negative num is in array.
arr = [-10, -20, -5, -5, -30]

largest = arr[0]
slargest = float('-inf')

for i in arr:
    if i > largest:
        slargest = largest
        largest = i

    elif i < largest and i > slargest:
        slargest = i

print("Largest:", largest)
print("Second Largest:", slargest)