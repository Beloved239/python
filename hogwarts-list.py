#Using Python Dictionary


#This Example is Key Values---

students = [
    {"name": "Hermione", "house": "Griffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Griffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Griffindor", "patronus": "Jack Russel terrier"},
    {"name": "Draco", "house": "Slytherin", "patronus": None},
]


for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")










#Python Dictionary uses words to access values
#This example is a key value pair
"""""
students = {
    "Hermione": ["Gryffindor",],
    "Harry" :"Gryffindor",
    "Ron" : "Gryffindor",
    "Draco" : "Slytherin"
}

for student in students:
    print(student, students[student], sep=", ")

"""""










"""""
students = ["Hermione", "Harry", "Ron"]

for student in students:
    print(student)

for i in range(len(students)):
    print(i, students[i])
"""""