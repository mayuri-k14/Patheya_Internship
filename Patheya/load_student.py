import json
student=[
    {"Name":"Rahul",
    "Age":32,
    "Marks":89},

    {"Name":"Priya",
    "Age":25,
    "Marks":98}
]

with open("student.json","w") as file:
    json.dump(student,file,indent=4)

with open("student.json","r") as file:
    data=json.load(file)

print(data)

for x in data:
    print(f"{x["Name"]}-{x["Age"]}-{x["Marks"]}")