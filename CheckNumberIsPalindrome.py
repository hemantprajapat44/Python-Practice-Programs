#Create function for input number from user
def get():
    return int(input("Enter the number: "))

#Create function for countDigits
def countDigits(num):
    count = 0
    
    for i in str(num):
        count += 1
        
    return count

#Create function for check number is Palindrome or not Palindrome
def checkPalindrome(num):
    rev = 0
    digits = countDigits(num)
    temp = num
    
    for i in range(digits):
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10
        
    return rev == num

#Call get function
num = get()

#Used if statment and call checkPalindrome function for check number is palindrome
if checkPalindrome(num):
    print("Number is palindrome")
else:
    print("Number is not palindrome")