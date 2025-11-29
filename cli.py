### frontend of the todo program which creates the codebase for the command line and graphical user interface
##from bonus5alt3_functions import get_todos, write_todos #will only work when they are in the same directories
from files.subfiles import bonus5alt3_functions

import time #this time module is located somewhere in the Python installation directory.

now=time.strftime("%b%d, %Y %H:%M:%S")
print(now)

while True:
    user_action=input("Type add or show/display or complete or exit")
    user_action=user_action.strip()

    if user_action.startswith("add"):
        todo=user_action[4:]

        todos= bonus5alt3_functions.get_todos()
        todos.append(todo+"\n")

        bonus5alt3_functions.write_todos(todos) #this is how you call a function in a different module

    elif user_action.startswith("show") or user_action.startswith("display"):

        todos= bonus5alt3_functions.get_todos()

        for index,item in enumerate(todos):
            item=item.strip('\n')
            print(f"{index+1}:-{item}")

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:]) #input is edit 2
            number=number-1

            todos= bonus5alt3_functions.get_todos()

            todos_new=input("Enter the new todo: ")
            todos[number]=todos_new +"\n"

            bonus5alt3_functions.write_todos(todos)

        except ValueError and IndexError: #only in case of ValueErrors:
            print("Your command is not valid")
            continue #runs on to the next cycle of the while loop by skipping the lines that follow


    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            number=number-1

            todos = bonus5alt3_functions.get_todos()

            index=number
            print(f"{todos[index].strip('\n')} is completed!!!")

            todos.pop(number)

            bonus5alt3_functions.write_todos(todos)

        except IndexError:
            print("There is no item with that number")
            continue

    elif user_action.startswith("exit"):
        break

    else:
        print("You have entered a wrong input")

print("Bye!")

