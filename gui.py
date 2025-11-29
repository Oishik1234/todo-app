from files.subfiles import bonus5alt3_functions

### here we will have to import third party libraries
import FreeSimpleGUI as sg

label=sg.Text("Type in a to-do list: ")
input_box=sg.InputText(tooltip="Enter todo")
add_button=sg.Button("Add")

window=sg.Window("My To-Do App",layout=[[label],[input_box, add_button]]) ### the thing inside() is the instance(object) of windows class
### layout expects a list ### one element of a list indicates one row

window.read() ### displays the gui
print("Nice")
window.close() ### closes the gui and ends the program when we press some button




