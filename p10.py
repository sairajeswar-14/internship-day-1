n = int(input("Enter a number:"))
num = abs(n)
total_sum=0
while num>0:
    digit = num % 10
    total_sum += digit
    num = num //10
    print("Sum of the digit{n} is",total_sum)