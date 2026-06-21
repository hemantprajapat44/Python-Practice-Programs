#Create function for input number from user
def get():
    num = int(input("Enter the number: "))
    return num

#Create function for calculate factoral of number
def calculateFactoral(num):
    fact = 1
    
    for i in range(1, num + 1):
        fact *= i
    
    return fact

#Call get function
num = get()
#Call calculaateFactoral function
result = calculateFactoral(num)

#print factorial of number
print("Factorial is: ", result)