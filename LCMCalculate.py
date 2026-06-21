#Create function for input the number from user
def get():
    return int(input("Enter the first number: "))

#Create function for calculate LCM
def LCM(num1, num2):
    for i in range(max(num1, num2), num1 * num2 + 1):
        if i % num1 == 0 and i % num2 == 0:
            return i
        

#Call get function        
num1 = get()
num2 = get()

#Create variable for store LCM result
lcm = LCM(num1,num2)
#Print the lcm 
print("LCM is:", lcm)