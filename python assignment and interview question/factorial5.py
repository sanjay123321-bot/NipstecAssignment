num=int(input("enter any number"))
factorial=1
if num<0:
    print("fact does not exist")
elif num==0 or num==1:
    print("factorial of num is 1")
else:
    for i in range(2,num+1):
        factorial=factorial*i
    print("factorial of",num,"is",factorial)
