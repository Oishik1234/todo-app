contents=["All carrots are to be sliced longitudinally",
          "The carrots were reportedly sliced",
          "The slicing process was well presented"]

filenames=["doc.txt","report.txt","presentation.txt"]

#multiple files = use of for loop
for content, filename in zip(contents, filenames):
    files=open(f"files2/{filename}",'w')
    files.write(content) #the individual elements of the list are strings
    files.close()

a=("I am a string "
   "on my own")
print(a)

file=open('file.txt','w')
file.write('snail')

#new problem
file=open(f"files/subfiles/members.txt",'r')
member=input("Enter a new member: ")+"\n"
fileList=file.readlines()
file.close()

file=open("files/subfiles/members.txt",'w')
fileList.append(member)
file.writelines(fileList)
file.close()

file=open("files/subfiles/members.txt",'r')
newFile=file.readlines()
for i in newFile:
    print(i.strip())

#new problem
filenames = ['doc.txt', 'report.txt', 'presentation.txt']
for filename in filenames:
    files=open(f"files/{filename}",'w')
    files.write("Hello")
    files.close()

#new problem
myList=["a.txt","b.txt","c.txt"]

for x in myList:
    files = open(f"/Users/oishikpal/Downloads/{x}", 'r')
    print(files.read())
    files.close()

###
temperatures=[10,12,14]
file=open('temp.txt','w')
file.writelines([str(temperature)+"\n" for temperature in temperatures]) #elements of the list given as parameter must be strings, they
# cannot be integers
file.close()

#with as
with open("temp.txt") as file: ##by default open("temp.txt") assigns 'r' to it
    print(file.read())
    print("Hello")

#print(file.read()) as we cannot work on a closed file(closed by with



