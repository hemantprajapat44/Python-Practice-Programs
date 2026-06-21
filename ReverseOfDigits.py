#Get number function
def get():
    return int(input("Enter the number: "))

#Digits count function
def countDigits(num):
    count = 0
    temp = num
    for i in str(temp):
        count += 1
        
    return count

#Reverse of digits
def reverseNumber(num):
    rev = 0
    digits = countDigits(num)
    temp = num
    
    for i in range(digits):
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10
        
    return rev

#call get function
num = get()

#print digits and reverse number
print("Digits =", countDigits(num))
print("Reverse =", reverseNumber(num))