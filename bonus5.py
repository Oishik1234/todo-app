
while True:
    user_action=input("Type add or show/display or complete or exit")
    user_action=user_action.strip()

    match user_action:
        case "add":
            todo=input("Enter a todo: ") + "\n" #"\n" is a breakline which will be added after the input line

            file=open('files/subfiles/todos.txt', 'r')
            todos=file.readlines() #creates a todos list containing elements from the todos.txt file
            file.close()

            todos.append(todo)

            file=open('files/subfiles/todos.txt', 'w') #open is a method that is used to create a file object, here w stands for write for read only you could write r
            file.writelines(todos) #in the previous line, a new todos.txt file is created and the old one is deleted
            file.close()

        case "show" | "display":
            file=open('files/subfiles/todos.txt', 'r')
            todos=file.readlines()
            file.close()
            for index,item in enumerate(todos):
                item=item.strip('\n')
                print(f"{index+1}:-{item}")
        case "edit":
            number = int(input("Enter the number of the todo to edit "))
            number=number-1
            todos_new=input("Enter the new todo: ")
            todos[number]=todos_new
        case "complete":
            number = int(input("Enter the number of the todo you completed "))
            number=number-1
            todos.pop(number)
        case "exit":
            break
        case _:
            print("You have entered a wrong input")

print("Bye!")

