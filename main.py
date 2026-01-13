def IsEven(number):
    if number ^ 1 == number +1:
        return True
    else:
        return False
    
number = int(input("Enter a number: "))

if IsEven(number):
    print(number, " is an even number")
else:
    print(number, " is not an even number")