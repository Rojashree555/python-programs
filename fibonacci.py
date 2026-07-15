def fibonacci(n):
    a=0
    b=1

    print("fiboncacci sequence")
    for i in range(n):
        print(a,end=" ")

        next_val=a+b
        a=b
        b=next_val

fibonacci(10)