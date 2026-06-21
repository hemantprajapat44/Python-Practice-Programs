#Create function for get size of an array from user
def getSizeOfArray():
    return int(input("Enter the size of array: "))

#Create function for create and give element of an array from user
def getElementOfArray(size):
    arr = []
    
    for i in range(size):
        num = int(input(f"Enter the element {i + 1}: "))
        arr.append(num)
        
    return arr

#Create function to input number to check in array form user give
def getNumberSerch():
    return int(input("Enter the search number to an array: "))

#Create function check occurences of number in array
def checkOccurences(arr, num):
    count = 0
    
    for i in arr:
        if i == num:
            count += 1
            
    return count
    
#Call get size of an array function
size = getSizeOfArray()
#Call get element of an array function
arr = getElementOfArray(size)
#Call get number serch in array
num = getNumberSerch()
#Call check occurences function
count = checkOccurences(arr,num)

#Print array
print("Array is: ", arr)
#Print the number to persint in an array
print(f"The number of occurences {num} is: ",count,"times")
