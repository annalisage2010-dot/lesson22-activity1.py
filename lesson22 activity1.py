number = int(input("Enter any number:"))
digits = len(str(number))
resultNumber = 0
temp = number
while temp > 0:
    digit= temp % 10
    resultNumber += digit ** digits
    temp //=10
if number == resultNumber:
    print("The number is an armstrong number")
else:
    print("The number is not an armstrong number")