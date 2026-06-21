#Import numpy libaray
import numpy as np

#Create getArray function
def getArray():
    size = int(input("Enter the size of array: "))
    
    arr = []
    
    for i in range(size):
        num = (int(input(f"Enter the element {i + 1}: ")))
        arr.append(num)
        
    return arr


#Create getNumpy2DArray function
def getNumpyArray2D():
    sizeRow = int(input("Enter the number of rows: "))
    sizeCol = int(input("Enter the number of columns: "))
    
    arr = np.zeros((sizeRow, sizeCol), dtype=int)
    
    for i in range(sizeRow):
        for j in range(sizeCol):
            arr[i][j] = int(input(f"Enter the elements [{i}] [{j}]: "))
            
    return arr