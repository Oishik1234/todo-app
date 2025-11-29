#strong password if 8 characters or longer, contains atleast one digit, contains atleast one uppercase letter

password=input("enter your password: ")

result={}

if len(password)>=8 :
    result["Length"]=True
else:
    result["Length"]=False

digit=False
for i in password:
    if i.isdigit():
        digit=True
result["Digit"]=digit

upper=False
for i in password:
    if i.isupper():
        upper=True
result["Upper"]=upper

'''
l=True
for i in result:
    if i==False:
        l=i
        print("Password is weak")
        break
if(l==True):
    print("Password is strong")
'''

#efficient way using all method
print(result)

if all(result.values()): #all(result.values())==True
    print("Password is Strong")
else:
    print("Password is Weak")


