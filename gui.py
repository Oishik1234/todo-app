from files.subfiles import bonus5alt3_functions as functions

### here we will have to import third party libraries
import FreeSimpleGUI as sg

label=sg.Text("Type in a to-do list: ")
input_box=sg.InputText(tooltip="Enter todo",key="todo")#the thing inside () is not a tuple as it is an instance of the class InputText
add_button=sg.Button("Add")

window=sg.Window("My To-Do App",
                 layout=[[label],[input_box, add_button]],
                 font=('Helvetica',20))
### the thing inside() is the instance(object) of windows class
### layout expects a list ### one element of a list indicates one row

while True:
    event,values=(window.read()) ### displays the gui ### returns a tuple (add, {'todo':'enter the todo in the box'})
    print(event)
    print(values)
    print("Nice")

    match event:
        case "Add":
            todos=functions.get_todos()
            new_todo=values['todo']
            todos.append(new_todo+'\n')
            functions.write_todos(todos)

        case sg.WIN_CLOSED: ###closes the program when we press the red cross button.
            break


window.close() ### closes the gui and ends the program when we press some button
