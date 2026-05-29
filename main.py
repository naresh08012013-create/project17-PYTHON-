input = int(input("Enter your age: "))
try:
    age = int(input)
    print("You entered a valid age.")
    if age % 2 == 0:
        print("You entered an even number.")
    else:
        print("You entered an odd number.")
except ValueError:
    print("You entered an invalid number.")