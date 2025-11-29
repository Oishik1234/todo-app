import json

with open("questions.json",'r') as file:
    content=file.read()

### print(content)

data=json.loads(content) #will now become a list(mother data structure[{}] (if {{}} was used then json.loads would return a dictionary) in the json file)

### print(data)

### print(type(content))
### print(type(data))

score=0
for question in data:
    print(question["question text"])
    for index, alternative in enumerate(question["alternatives"]):
        print(f"{index+1}-{alternative}")
    user_choice=int(input("Enter your answer: "))
    question["user_answer"]=user_choice
    if question["correct answer"]==user_choice:
        score+=1

for index,question in enumerate(data):
    message=f"{index+1} - Your answer: {question["user_answer"]}, correct answer: {question['correct answer']}"
    print(message)

print("Your final score:",score,"/",len(data))

