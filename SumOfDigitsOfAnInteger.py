#Create function for input number from user
def get():
    num = int(input("Enter the number: "))
    return num

#Create function for calculate sum of digits of an integer
def addDigits(num):
    sum = 0
    for digits in str(num):
        sum += int(digits)
    return sum

#Call get function        
num = get()
#Create variable to call addDigits function and store it value
result = addDigits(num)
#Print result 
print(result)