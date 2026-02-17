def cube(number):
    return number ** 3
num = int(input("Enter a number: "))
result = cube(num)
if num % 3 == 0:
    print("The cube of", num, "is", result)
else:  
    print("The cube of", num, "is not calculated because the number is not a multiple of 3.")
