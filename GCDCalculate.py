#Create function for input number from user
def get():
   return int(input("Enter the number: "))

#Create function for calculated GCD
def GCD(num1, num2):
    gcd = 1
    
    for i in range(1, min(num1, num2) + 1):
        if num1 % i == 0 and num2 % i == 0:
            gcd = i
            
    return gcd
        

#Call get function and input two numbers        
num1 = get()
num2 = get()

#Create result varibale for stroe GCD result
result = GCD(num1,num2)
#Print the result function
print("GCD is:", result)