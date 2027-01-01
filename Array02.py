# Find the 2nd largest element in an array
arr = [1,2,4,7,7,5]
largest = arr[0]
slargest = -1

for i in arr:
    if i > largest:
        slargest = largest
        largest = i
    elif i < largest and i > slargest:
        slargest = i
print("Largest:- ", largest)
print("Second Largest:- ", slargest)            