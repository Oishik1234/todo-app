
while True:
    user_action=input("Type add or show/display or complete or exit")
    user_action=user_action.strip()

    if user_action.startswith("add"):
        todo=user_action[4:]

        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        todos.append(todo+"\n")

        with open('files/subfiles/todos.txt', 'w') as file:
            file.writelines(todos)

    elif user_action.startswith("show") or user_action.startswith("display"):

        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        for index,item in enumerate(todos):
            item=item.strip('\n')
            print(f"{index+1}:-{item}")

    elif user_action.startswith("edit"):
        try:
            number = int(user_action[5:]) #input is edit 2
            number=number-1

            with open('files/subfiles/todos.txt', 'r') as file:
                todos = file.readlines()

            todos_new=input("Enter the new todo: ")
            todos[number]=todos_new +"\n"

            with open('files/subfiles/todos.txt', 'w') as file:
                file.writelines(todos)

        except ValueError and IndexError: #only in case of ValueErrors:
            print("Your command is not valid")
            continue #runs on to the next cycle of the while loop by skipping the lines that follow


    elif user_action.startswith("complete"):
        try:
            number = int(user_action[9:])
            number=number-1

            with open('files/subfiles/todos.txt', 'r') as file:
                todos = file.readlines()

            index=number
            print(f"{todos[index].strip('\n')} is completed!!!")

            todos.pop(number)

            with open('files/subfiles/todos.txt', 'w') as file:
                file.writelines(todos)

        except IndexError:
            print("There is no item with that number")
            continue

    elif user_action.startswith("exit"):
        break

    else:
        print("You have entered a wrong input")

print("Bye!")

