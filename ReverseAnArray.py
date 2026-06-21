#Import getArray function from pymodul
from pymodul import getArray

#Create function for reverse array
def reverse(arr):
    for i in range(len(arr)//2):
        swap = arr[i]
        arr[i] = arr[(len(arr) - 1) - i]
        arr[(len(arr) - 1) - i] = swap
    return arr
        
#Call getArray function        
arr = getArray()
#Print the reverse array
print("The reverse array is: ", reverse(arr))