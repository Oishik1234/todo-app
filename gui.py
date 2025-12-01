from files.subfiles import bonus5alt3_functions as functions

### here we will have to import third party libraries
import FreeSimpleGUI as sg
import time

sg.theme('DarkBlue')

clock_label=sg.Text("",key='clock')
label=sg.Text("Type in a to-do list: ")
input_box=sg.InputText(tooltip="Enter todo",key="todo_enter")#the thing inside () is not a tuple as it is an instance of the class InputText
add_button=sg.Button("Add")
list_box=sg.Listbox(values=functions.get_todos(),key='todos_list',
                    enable_events=True,size=[45,10])
edit_button=sg.Button("Edit")
complete_button=sg.Button("Complete")
exit_button=sg.Button("Exit")

window=sg.Window("My To-Do App",
                 layout=[[clock_label],[label],[input_box, add_button],[list_box,edit_button,complete_button],[exit_button]],
                 font=('Helvetica',15))
### the thing inside() is the instance(object) of windows class
### layout expects a list ### one element of a list indicates one row

while True:

    event,values=(window.read(timeout=200))

    ### timeout=10 means the loop runs every 200 milliseconds, without it it would run only if a button or
    ### a todo from todos_list is pressed

    ### displays the gui ### returns a tuple (add, {'todo':'enter the todo in the box'})
    ### print(window.read())

    window['clock'].update(value=time.strftime("%b%d, %Y %H:%M:%S"))

    ### when I press on one the elements in the todos list:
    # ('todos_list', {'todo_enter': 'new todo I want to add', 'todos_list': ['hell nahh\n']})

    ### when I press on add button:
    # ('Add', {'todo_enter': 'new thing', 'todos_list': ['hell nahh\n']})

    ### when I press on edit button:
    # ('Edit', {'todo_enter': 'new thing', 'todos_list': ['hell nahh\n']})

    ### when I press on add button only without pressing on a todo in the todos_list
    # ('Add', {'todo_enter': 'I want to make soup', 'todos_list': []})

    ### print(1,event) ### todos_list, Add, or Edit
    ### print(2,values)
    ### print(3,values['todo_enter'])


    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values['todo_enter']
            todos.append(new_todo+'\n')
            functions.write_todos(todos)
            window['todos_list'].update(values=todos)
            window['todo_enter'].update(value="")

        case "Edit":
            try:
                todo_to_edit=values['todos_list'][0] ### the [0] basically gets the string not the list
                ### Error_Handing: If the user doesnt select any todo and presses the edit button, it will give an error
                ### as there is no [0] element.

                new_todo=values['todo_enter'].strip()

                todos=functions.get_todos()
                index=todos.index(todo_to_edit)
                todos[index]=new_todo + "\n"
                functions.write_todos(todos)
                window['todos_list'].update(values=todos) ###window['todos'] calls the list_box instance using its key,'todos'
                ### update is a method of the class, ListBox ### the list is updated with the new todos list
                window['todo_enter'].update(value="")

            except IndexError:
                sg.popup("Please select an item first",font=('Helvetica',15))

        case "Complete":
            try:
                todo_completed=values['todos_list'][0]
                todos=functions.get_todos()
                todos.remove(todo_completed)
                functions.write_todos(todos)
                window['todos_list'].update(values=todos)
                window['todo_enter'].update(value="")
            except IndexError:
                sg.popup("Please select an item first",font=('Helvetica',15))

        case "Exit":
            break

        case "todos_list":
            window['todo_enter'].update(value=values['todos_list'][0].strip())

        case sg.WIN_CLOSED: ###closes the program when we press the red cross button.
            break

print("Bye")
window.close() ### closes the gui and ends the program when we press some button

