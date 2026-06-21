#Import getArray funcion from pymodul
from pymodul import getArray

#Call getArray function
arr = getArray()

#Create function for calculate sum of an array
def find_sum(arr):
    total = 0
    
    for i in arr:
        total += i
        
    return total

#Create function for calculate average an array
def CheckAverage(sum, arr):
    return sum / len(arr)
        

#Call find_sum function        
sum = find_sum(arr)
#Call CheckAverage fuction
ave = CheckAverage(sum,arr)

#Print sum of an array
print("Sum:", sum)
#Print average of an array
print("Average: ", ave)