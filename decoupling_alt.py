feet_inches=input("Enter feet and inches: ")

def parse(feet_inches_local):
    parts = feet_inches_local.split(" ")
    feet = float(parts[0])
    inches = float(parts[1])
    return feet,inches #return it as a tuple (feet,inches)

def convert(feet,inches):
    meters=feet*0.3048+inches*0.0254
    return meters

f,i=parse(feet_inches) #f for first element of the tuple and i for the second element of the tuple
print("fi",f,i)

result=convert(f,i)
print(result)

if result<1:
    print("Kid is too small")
else:
    print("Kid can use the slide")