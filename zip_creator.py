import zipfile
import pathlib

def zip_file(filepaths, dest_folder):

    dest_path = pathlib.Path(dest_folder,"compressed.zip")


    with zipfile.ZipFile(dest_path,'w') as file:
    ### w is kept so as to create a new zip folder(not open an existing one)
        for filepath in filepaths:
            filepath = pathlib.Path(filepath)
            # ARG 1 (filepath): The absolute path to find the file on your computer
            # ARG 2 (arcname): The name the file will have INSIDE the zip
            file.write(filepath, arcname=filepath.name)

if __name__ == "__main__":
    zip_file(filepaths=["bonus1.py","bonus2.py"],dest_folder="newfile")

