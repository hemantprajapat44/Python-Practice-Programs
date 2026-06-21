#import getArray function in pymodul
from pymodul import getArray

#Call the getArray function
arr = getArray()
#Input the delete number from user
num = int(input("Enter the number you want to delete: "))

#Create the DeleteElement function
def DeleteElement(arr, num):
    newarr = []
    for i in range(len(arr)):
        if arr[i] != num:
            newarr.append(arr[i])
            
    return newarr

#print the Origanel array
print("Origanel array: ", arr)
#print the new array
print("The new array is: ", DeleteElement(arr, num))