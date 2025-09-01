factorial=input("Enter a number to compute its factorial: ")
factorial=int(factorial)
result=1
for i in range(1,factorial+1):
    result=result*i
print("The factorial of",factorial,"is",result)