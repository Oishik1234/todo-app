
#### stack - LIFP
test=[1,2,3,4,5,6]


def push(listTest,val):
    listTest.append(val)

def pop(listTest):
    if len(listTest) -1 == 0:
        print("Empty list")
    else:
        listTest.__delitem__(len(listTest)-1)

push(test,7)
push(test,8)
push(test,9)
print(test)
pop(test)
pop(test)
pop(test)
pop(test)
pop(test)



print(test)