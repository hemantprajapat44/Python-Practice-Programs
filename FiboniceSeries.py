#Crate function for input number from user
def get():
    return int(input("Enter the number: "))

#Create function to check fibbonice series
def fiboniceSeries(num):
    a = 0
    b = 1
    
    for i in range(num):
          if a > num:
            break
      
          print(a, end=" ")
      
          c = a + b
          a = b
          b = c
      
#Call get function      
num = get()
#Call fiboniceSeries function
fib = fiboniceSeries(num)

#Print fibonice series
print("Fibonice series: ", fib)