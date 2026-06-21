#Input array function from pymodul
from pymodul import getArray

#Create function for check array is sort
def checkSort(arr):
    acc = True
    dec = True
    
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            acc = False
        
        if arr[i] < arr[i + 1]:
            dec = False
            
    return acc or dec
    
arr = getArray()
print("Array is: ", arr)


#Check array is sort or notSort put if statment and call checkSort function
if checkSort(arr):
    print("The array is sort")
else:
    print("The array is not sort")