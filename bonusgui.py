import FreeSimpleGUI as sg
import zip_creator as zip


label1=sg.Text("Select files to compress:")
input1=sg.Input()
choose_button1=sg.FilesBrowse("Choose",key='files')

label2=sg.Text("Select destination folder:")
input2=sg.Input()
choose_button2=sg.FolderBrowse("Choose",key='folder')
compress_button=sg.Button("Compress")
output_label=sg.Text("",key='output')

window=sg.Window(title="File Compressor",
                 layout=[[label1,input1,choose_button1],
                         [label2,input2,choose_button2],
                         [compress_button,output_label]],)

### print(window.read())## a tuple ('Compress' (name of the button) ,{0: 'name of the files to compress', 'Choose': 'name of the files to compress', 1: 'name of the destination folder', 'Choose0': 'name of the destination folder'})

while True:
    event, values = window.read()

    # 1. Check if the user closed the window
    if event == sg.WIN_CLOSED:
        break

    # 2. Check if the compress button was clicked
    elif event == "Compress":
        filepaths = values['files'].split(";")
        folderpath = values['folder']

        zip.zip_file(filepaths, folderpath)
        window['output'].update(value="Compression completed!")

window.close()