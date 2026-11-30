import json

with open("data/emps.json", "r") as file:
    emp = json.load(file)

print(emp)