#Import getNumpyArray2D function from pymodul
from pymodul import getNumpyArray2D

#Call getNumpyArray2D function
arr = getNumpyArray2D()

#Create function for calculate sum of two diagonal elements in 2D array
def sumOfTwoDiagonalElements(arr):
    sum = 0
    for i in range(len(arr)):
        sum += arr[i][i]
        
        if i != len(arr) - 1 - i:
            sum += arr[i][len(arr) - 1 - i]
            
    return sum

#Create variable for call sumOfTwoDiagonalElements function and store it value
sum = sumOfTwoDiagonalElements(arr)

#Print sum of two diagonal elements of 2D array
print("Sum of two diagonal elements is :",sum)