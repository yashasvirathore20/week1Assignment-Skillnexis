def checkEven(num):
    if num % 2 == 0:
        print("Even")
    elif num % 2 != 0:
        print("Odd")

def checkPrime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

num = int(input("Enter a number: "))

if checkPrime(num):
    print("Prime Number")
else:
    print("NOT a Prime Number")

checkEven(num)
checkPrime(num)


