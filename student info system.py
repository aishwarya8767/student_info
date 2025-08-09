# create a simple program that stores and displays student details.
#   1 . create a dictionary for a student
student = {
    "name": "aishwarya",
    "age": 20,
    "marks": [85.5, 90.0, 78.5],
    "passed": True
}

print("student details:")
print("name:", student["name"])
print("age:", student["age"])
print("marks:", student["marks"])
print("passed:", student["passed"])

average = sum(student["marks"]) / len(student["marks"])
print("average marks:", average)

#using list
student = [
    {
    "name": "abc",
    "age": 20,
    "marks": [85.5, 90.0, 78.5],
    "passed": True
    },
    {
        "name": "xyz",
        "age": 19,
        "marks": [85.5, 90.0, 89.5],
        "passed": True
    }
]

for s in student:
    avg = sum(s["marks"]) / len(s["marks"])
    print(f"{s['name']} - average: {avg}")
