#Create function for Input number from user
def get():
    return int(input("Enter the number: "))

#Call get function
num = get()

#Create function for countDigits
def countDigits(num):
    count = 0
    
    for i in str(num):
        count += 1
        
    return count

#Create function for check number is Armstrong or not Armstrong
def checkArmstrong(num):
    digits = countDigits(num)
    total = 0
    
    for digit in str(num):
        total += int(digit) ** digits
        
    return total == num

#Used if statement for check and call checkArmstrong function for the number is Armstrong
if checkArmstrong(num):
    print("is Armstrong")
else:
    print("is not Armstrong")