import glob

myFiles= glob.glob("*.txt")
myFiles1= glob.glob("files/*.txt")
myFiles2= glob.glob("files/subfiles/*.txt")
print(myFiles)
print(myFiles1)
print(myFiles2)

for filepath in myFiles:
    with open(filepath,'r') as file:
        print(file.read().title())

