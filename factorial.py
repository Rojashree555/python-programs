def factorial(n):
    if n<=0:
        return 1
    else:
        return n*factorial(n-1)

result=factorial(10)
print(f"The factorial of 10 is {result}")

number=5
factorial=1
if number<0:
   print("factorial of negative number cannot be defined")
elif number==0:
    print("factorial of zero is 1")
else:
    for i in range(1,number+1):
        factorial=factorial*i
        print(f"factorial of {number} is {factorial}")