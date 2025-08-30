
def factorial(n):
    if n==1 or n==0:
        return 1
    else:
        return n*factorial(n-1)
n=int(input('Enter the number to find factorial: '))
x=factorial(5)
print("Factorial of ",n,'is',x)
    
    
    
    
    

