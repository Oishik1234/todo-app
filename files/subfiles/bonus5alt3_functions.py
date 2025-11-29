### backend of todo program which is the codebase which dfoes the processing part of the frontend and sends data to frontbase
FILEPATH = "files/subfiles/todos.txt" ### a variable written in caps implies its a constant that will remain constant
# throughout the program

def get_todos(filepath=FILEPATH): ##default parameter
    #docstrings
    """
    Read a text file and
    return a list of to do items
    """
    with open(filepath, 'r') as file_local:
        todos_local = file_local.readlines()
    return todos_local
##print(help(get_todos))

text ="""
We are launching a to do app
It is a very useful app
It will help monitor your tasks
"""
print(text) # """ helps to indent in the way the message is typed(does not happen for single quotes)

def write_todos(todos_arg,filepath=FILEPATH): # non default parameter(todos_arg) should be before a default one(filepath)
    """ Write the to do items list in the text file """
    with open(filepath, 'w') as file:
        file.writelines(todos_arg)
    return None

### print(__name__) ### when this module is executed, __name__="__main__"
### but when bonus5alt3 is executed __name__ = "files.subfiles.bonus5alt3_functions"

if __name__=="__main__":
    print("Hello")
