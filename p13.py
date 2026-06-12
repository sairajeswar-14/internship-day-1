n = int(input("Enter num:"))
if n<=1:
    print("Not a prime")
else:
    prime = True
    for i in range(2,n):
        if n % i == 0:
            prime = False
            break;
if prime:
        print(f"{n} is prime")
else:
        print("not prime")