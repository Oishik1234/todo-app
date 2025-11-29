#In Python, there are two types of errors, Syntax errors and exceptions
### try except block: The try block is first executed. If there is an error, the except block is executed if the error matches
# with the error in the exception block, otherwise output is kept on hault and error is shown as output.
#The Try except block catches only exceptions, not Syntax errors
# exception errors are bascially runtime errors (like index out of bound error)
### grammar checker of the interpreter first checks the syntax errors and then, if it gives a green light, the interpreter
# converts the code into Machine Language and then runs it and checks for errors, if any.
### ValueError(eg, instead of a string u enter an integer) ,IndexError(eg, Index out of bounds error), ZeroDivisionError
### A value is not present in the list. This is a ValueError
### Yes, in Python, if you use a bare except statement without specifying an exception type, it will catch all built-in and
# user-defined exceptions that inherit from the base class BaseException.

try:
    width=float(input("enter the width of the rectangle:"))
    length=float(input("enter the length of the rectangle:"))

    if width==length:
        exit("That looks like a square") #exits from the program

    area=width*length
    print(f"{area}")

    ### This code will give a ValueError when we input width=four instead of width=4

except ValueError:
    print("Please enter a number")

#>1exception blocks can be present
try:
    total_value = float(input("Enter total value: "))
    value = float(input("Enter value: "))
    percentage = value / total_value * 100
    print(f"That is {percentage}%")

except ValueError:
    print("You need to enter a number. Run the program again")
except ZeroDivisionError:
    print("Your total value cannot be zero")

#Error(one more type)
try:
    "a" + 2
except TypeError:
    print("Cannot add number to string.")
