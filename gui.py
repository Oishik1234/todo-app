from files.subfiles import bonus5alt3_functions as functions

### here we will have to import third party libraries
import FreeSimpleGUI as sg

label=sg.Text("Type in a to-do list: ")
input_box=sg.InputText(tooltip="Enter todo",key="todo")#the thing inside () is not a tuple as it is an instance of the class InputText
add_button=sg.Button("Add")
list_box=sg.Listbox(values=functions.get_todos(),key='todos',
                    enable_events=True,size=[45,10])
edit_button=sg.Button("Edit")

window=sg.Window("My To-Do App",
                 layout=[[label],[input_box, add_button],[list_box,edit_button]],
                 font=('Helvetica',15))
### the thing inside() is the instance(object) of windows class
### layout expects a list ### one element of a list indicates one row

while True:
    event,values=(window.read()) ### displays the gui ### returns a tuple (add, {'todo':'enter the todo in the box'})
    print(1,event)
    print(2,values)
    print(3,values['todos'])
    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values['todo']
            todos.append(new_todo+'\n')
            functions.write_todos(todos)
            window['todos'].update(values=todos)

        case "Edit":
            todo_to_edit=values['todos'][0]
            new_todo=values['todo']

            todos=functions.get_todos()
            index=todos.index(todo_to_edit)
            todos[index]=new_todo
            functions.write_todos(todos)
            window['todos'].update(values=todos) ###window['todos'] calls the list_box instance using its key,'todos'
            ### update is a method of the class, ListBox ### the list is updated with the new todos list

        case "todos":
            window['todo'].update(value=values['todos'][0])
        case sg.WIN_CLOSED: ###closes the program when we press the red cross button.
            break


window.close() ### closes the gui and ends the program when we press some button
