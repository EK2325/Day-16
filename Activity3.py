def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)
    
num=int(input("Enter a number: "))

if num< 0:
    print ("Factorial numbers do not exist for negative numbers")
else:
    print(f"The factorial of {num} if {factorial(num)}")