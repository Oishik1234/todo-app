def greet(message):
    new_message=message.capitalize()
    print("Hehe") #this will not be printed if the function greet() is not called
    return new_message #if return statement is not writen greeting = None and None will be printed

greeting=greet("hello world") #this function will initialize greeting with new message
# and since the function greet was called, "Hehe" will also be printed out
##greeting is an outside scope variable (also called global variable) (those defined outside the class)

print(greeting)
# print(new_message), print(message) -> will give an error as the scope of the variable,
# new_message is local to the function greet()

print(f"length of '{greeting}' is : {len(greeting)}")