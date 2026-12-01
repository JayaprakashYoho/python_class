import csv
import json

names=["arun", "priya", "rahul", "divya", "karthik"]

with open("names.txt","w")as f:
    for name in names:
        f.write(name + "\n")

with open("names.txt","r")as f:
    for number,line in enumerate(f, start=1):
        print(f"{number}.{line.strip()}")

students=[
    {"name": "arun",  "marks": 45},
    {"name": "priya",  "marks": 58},
    {"name": "rahul",  "marks": 72},
    {"name": "divya",  "marks": 88},
    {"name": "karthik", "marks": 60},
]

with open("students.csv", "w",newline="")as f:
    writer = csv.DictWriter(f, fieldnames=["name",  "marks"])
    writer.writeheader()
    writer.writerows(students)


above_60 =[]
with open("students.csv","r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if int(row["marks"]) >60:
            above_60.append(f"{row['name']} {row['marks']}")

print("above 60:", " | " .join(above_60))

with open("students.json", "w") as f:
    json.dump(students,f,indent=2)

with open("students.json", "r") as f:
    loaded = json.load(f)

try:
    with open("missing.txt", "r")as f:
        print(f.read())
except FileNotFoundError:
    print("missing.txt -> file not found")    
    
    
    
