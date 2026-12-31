# Q1. Find the largest element in an array
def largest_element(a):
    largest = a[0]
    for i in range(len(a)):
        if a[i] > largest:
            largest = a[i]
    
    return largest 
a = [1,2,3,4,5]
result = largest_element(a)   
print(result)





