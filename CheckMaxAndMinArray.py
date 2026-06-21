#Input array function from pymodul
from pymodul import getArray

#Create function to check min value into array
def min(arr):
    min = arr[0]
    
    for i in arr:
        if i < min:
            min = i
            
    return min

#Create function to check max value into array
def max(arr):
    max = arr[0]
    
    for i in arr:
        if i > max:
            max = i
            
    return max 

#Call getArray function
arr = getArray()
#Call min function
minum = min(arr)
#Call max function
maxmum = max(arr)

#Print minumem value of array
print("Minumem is: ", minum)
#Print maximum value of array
print("Maximum is: ", maxmum)
