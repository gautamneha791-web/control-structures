# program to check if a number is even or odd

# taking integer input from the user
number = int(input("Enter a integer: "))

# checking if the number is even or odd
if number % 2 == 0:
    print(number, "is an even number.")
else:
    print(number, "is an odd number.")