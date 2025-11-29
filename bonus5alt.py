
while True:
    user_action=input("Type add or show/display or complete or exit")
    user_action=user_action.strip()

    if "add" in user_action or "new" in user_action or "more" in user_action:
        todo=user_action[4:]

        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        todos.append(todo+"\n")

        with open('files/subfiles/todos.txt', 'w') as file:
            file.writelines(todos)

    elif "show" in user_action or "display" in user_action:

        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        for index,item in enumerate(todos):
            item=item.strip('\n')
            print(f"{index+1}:-{item}")

    elif "edit" in user_action:
        number = int(user_action[5:]) #input is edit 2
        number=number-1

        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        todos_new=input("Enter the new todo: ")
        todos[number]=todos_new +"\n"

        with open('files/subfiles/todos.txt', 'w') as file:
            file.writelines(todos)

    elif "complete" in user_action:
        number = int(user_action[9:])
        number=number-1
        with open('files/subfiles/todos.txt', 'r') as file:
            todos = file.readlines()

        index=number
        print(f"{todos[index].strip('\n')} is completed!!!")

        todos.pop(number)

        with open('files/subfiles/todos.txt', 'w') as file:
            file.writelines(todos)

    elif "exit" in user_action:
        break

    else:
        print("You have entered a wrong input")

print("Bye!")

