num=int(input("Enter a number"))

prime=1

if num<=1:
    prime=0
else:
    for i in range(2,num):
        if(num%i==0):
            prime=0
            break

if(prime!=0):
    print("It is a prime number")
else:
    print("It is not a prime number")


