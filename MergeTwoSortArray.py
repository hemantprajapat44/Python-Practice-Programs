#Import getArray function from pymodul
from pymodul import getArray

#Create function for merge two sort array
def mergeSortArray(arr1, arr2):
    merge = []
    
    for i in arr1:
        merge.append(i)
        
    for i in arr2:
        merge.append(i)
        
    merge.sort()
    
    return merge

#Call getArray function or input arr1 and arr2 from user
arr1 = getArray()
arr2 = getArray()

#Print arr1
print("arr1 is: ",arr1)
#Print arr2
print("arr2 is: ",arr2)

#Create newArray for show merge two sort array
newArray = mergeSortArray(arr1,arr2)
#Print newArray
print("The array merge is: ",newArray)