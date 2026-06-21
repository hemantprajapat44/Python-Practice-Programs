#Input getNumpyArray2D function from pymodul
from pymodul import getNumpyArray2D

#Call getNumpyArra2D function
arr = getNumpyArray2D()
#Input serch element in array from user
num = int(input("Enter the numer you want to search: "))

#Create function for search element in 2d array
def serarchElementInto2DArray(arr,num):
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == num:
              print("The",num,"on index",arr[i][j])
              found = True
              
    if not found:
        print("Element is not found")
            
            
#Print arr            
print(arr)
#Print serch element in 2d array
print(serarchElementInto2DArray(arr,num))