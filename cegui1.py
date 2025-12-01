import FreeSimpleGUI as sg
import ceguiconvertor as converter

feet=sg.Text("Enter feet: ")
input_feet=sg.Input(key="feet")

inches=sg.Text("Enter inches: ")
input_inches=sg.Input(key="inches")

add_button=sg.Button("Convert")
meters=sg.Text("",key="meters")

window=sg.Window(title="Convertor",layout=[[feet,input_feet],[inches,input_inches],[add_button,meters]])

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED:
        break

    elif event == "Convert":
        print(values['inches'])
        inches_cal=int(values['inches'])
        feet_cal=int(values['feet'])
        print(inches_cal,feet_cal)
        meters=converter.convert(feet_cal,inches_cal)
        print(meters)
        window["meters"].update(f"{meters}m")

