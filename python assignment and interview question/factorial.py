def factorial(n):
    if n < O:
        return 0
    elif n == 0 or n== 1:
            return 1
    else:
        fact = 1
        while(n > 1):
            fact *= n
            n -= 1
        return fact
    
    
 num = int(input("enter any no you want to fuctorial"))
 print("Factorial of",num,"is",factorial(num))
