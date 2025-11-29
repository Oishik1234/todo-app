filenames=["1.doc","1.report","1.presentation"]


for filename in filenames: #one of the ways(equivalent of list comprehension #better way is list comprehension
    filename = filename.replace('.', '-', 1) + ".txt"
    print(filename)

filenames=["1.doc","1.report","1.presentation"]

#using list comprehension
filenames=[filename.replace('.','-',1) +".txt" for filename in filenames]#list comprehension.
print(filenames)

#example
usernames = ["john 1990", "alberta1970", "magnola2000"]
usernames = [len(username) for username in usernames]
print(usernames)

#example
user_entries = ['10', '19.1', '20']
user_entries = [float(entry) for entry in user_entries]
print(sum(user_entries)) #can be used to find the sum of numbers in a list