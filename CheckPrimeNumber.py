#Create function to input number from user
def get():
    return int(input("Enter the number: "))

#Create function to check number is prime or not prime
def primeNumber(num):
    count = 0
    
    for i in range(2, num):
        if num % i == 0:
            count += 1
            
    if count == 0 and num > 1:
        print("The number is prime")
    else:
        print("The number is not prime")
        
#Call get function        
num = get()

#Call prime number function
primeNumber(num)