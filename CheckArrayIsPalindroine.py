#Input getArray function from pymodul
from pymodul import getArray

#Create the function for check array is palindrome
def checkPalindrome(arr):
    for i in range(len(arr)//2):
        if arr[i] != arr[len(arr)-1-i]:
            return False
        
    return True

#Call the getArray function
arr = getArray()

#Check the array is palindrome to put if statment and call the checkPalindrome function
if checkPalindrome(arr):
    print("The array is palindrome")
else:
    print("The array is not palindorme")