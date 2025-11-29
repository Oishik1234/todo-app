seq=range(10)# 0 to 9
print(seq)

for i in range(2,10): #range(start,stop),stop is not included #[2,9]
    print(i)

print('\n')

for j in range(2,10,2): #range(start,stop,step size),stop is not included #[2,9]
    print(j,end=" ")

print('\n')

for k in range(100,0,-2):
    print(k,end=" ")

"""
*
**
***
****
*****
"""
print()
#r=5, i=number of rows
for i in range(1,6):
    for j in range(1,i+1):
        print("*",end="")
    print()

"""
*****
****
***
**
*
"""
print()
n=5
for i in range(1,n+1):
    for j in range(i,n+1):
        print("*",end="")
    print()

###
print()
n=5
for i in range (1,n+1):
    for j in range(i,n+1):
        print(" ",end="")
    for k in range(1,i+1):
        print("*",end="")
    print()

###
for i in range (1,n+1):
    for j in range(1,i+1):
        print(" ",end="")
    for k in range(i,n+1):
        print("*",end="")
    print()

###
print()
for i in range (1,n+1):
    for j in range(i,n+1):
        print(" ",end="")
    for k in range(1,i):
        print("*",end="")
    for l in range(1,i+1):
        print("*",end="")
    print()

###
for i in range (1,n+1):
    for j in range(1,i+1):
        print(" ",end="")
    for k in range(i,n):
        print("*",end="")
    for l in range(i,n+1):
        print("*",end="")
    print()
