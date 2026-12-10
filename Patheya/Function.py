def hello():
    print("Hello World")

def calculator():
    a= float(input("Enter first number: "))
    b= float(input("Enter second number: "))

    print("Addition: ",a + b)
    print("subtraction: ",a - b)
    print("multiplication: ",a * b)
    if b != 0:
        print("division: ",a / b)
    else:
        print("Cannot divide by zero")

    

def prime():
    num = int(input("Enter a number: "))
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


def frequency():
    str=input("Enter a string: ")
    str1=str.lower().split()
    f={}

    for word in str1:
        if word in f:
            f[word]+=1
        else:
            f[word]=1

    print("Word frequency: ")

    for word,count in f.items():
        print(word,":",count)

choice=0
while choice!=5:
    print("\n----- MAIN MENU -----")
    print("1. Hello World")
    print("2. Calculator")
    print("3. Prime Number")
    print("4. Word Frequency")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    match choice:
        case 1:
            hello()

        case 2:
            calculator()

        case 3:
            if prime():
                print("Prime number")
            else:
                print("Not a prime number")
               
        case 4:
            frequency()

        case 5:
            print("Thank you!")
            break

        case _:
            print("Invalid choice! Please try again.")