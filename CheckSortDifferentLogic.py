#Import getArray function from pymodul
from pymodul import getArray

#Create function to check the array is accinding or not accinding
def isInce(arr):
    for i in range(1, len(arr)):
        if arr[i] < arr[i - 1]:
            return False
    return True
    
#Create function to check the array is deccinding or not deccinding
def isDec(arr):
    for i in range(1, len(arr)):
        if arr[i] > arr[i - 1]:
            return False
    return True
    
#Call get array function
arr = getArray()

#Call isInce function
isIncere = isInce(arr)
#Call isDec function
isDece = isDec(arr)

#Used if statement for check the array is sort or not sort
if isIncere or isDece:
    print("The array is sort")
else:
    print("The array is not sort")