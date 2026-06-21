#Import getNumpyArray2D function form pymodul
from pymodul import getNumpyArray2D
#Import numpy 
import numpy as np

#Call getNumpyArray2D function
arr = getNumpyArray2D()

#Create function for calculate sum of all array element
def findSumAndAverage(arr):
    sum = 0
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            sum += arr[i][j]
            
            
    return sum

#Calculate average of an array
aver = np.average(arr)
#Store the sum of an array
sumof = findSumAndAverage(arr)

#Print the average of an array 
print("The average of an array is :",aver)
#Print the sum of an array
print("The sum of an array is :", sumof)