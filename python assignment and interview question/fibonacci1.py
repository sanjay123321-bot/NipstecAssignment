terms = int(input("Enter the terms "))  
# first two intial terms  
a = 0  
b = 1  
i = 0  
print("Fibonacci sequence:")
print(a)
print(b)
while (i <=terms) :  
      
       sum = a + b
       print(sum)
       # updateing values  
       a = b  
       b = sum
       i=i+1
     
       
