
gradebook = {
    "Alice Johnson": {
        "dob": "2010-03-15",
        "grades": {
            "Math": 88,
            "Science": 91,
            "Art": 95
        },
        "comment": "Very consistent and creative!"
    },
    "Marcus Lee": {
        "dob": "2009-07-22",
        "grades": {
            "Math": 75,
            "Science": 78,
            "Art": 82
        },
        "comment": "Improving steadily in all areas."
    },
    "Ravi Patel": {
        "dob": "2011-11-05",
        "grades": {
            "Math": 92,
            "Science": 85,
            "Art": 89
        },
        "comment": "Excellent performance in Math!"
    }
}

# Step 2: Print grade report for each student

print("\n🎓 STUDENT GRADEBOOK REPORT")
print("-" * 35)

for student, info in gradebook.items():
    print(f"\n📘 Name: {student}")
    print(f"🎂 DOB: {info['dob']}")
    print("📝 Grades:")
    for subject, score in info["grades"].items():
        print(f"   {subject:<10} → {score}")
    print(f"💬 Comment: {info['comment']}")

# Step 3: Enhanced report with average grade

print("\n🎓 STUDENT GRADEBOOK REPORT")
print("-" * 40)

for student, info in gradebook.items():
    print(f"\n📘 Name: {student}")
    print(f"🎂 DOB: {info['dob']}")
    print("📝 Grades:")

    total = 0
    count = 0
    for subject, score in info["grades"].items():
        print(f"   {subject:<10} → {score}")
        total += score
        count += 1

    average = total / count
    print(f"📊 Average Grade: {round(average, 2)}")
    print(f"💬 Comment: {info['comment']}")

# Step 4: Add a new student dynamically
print("\n➕ ADD A NEW STUDENT TO THE GRADEBOOK")
new_name = input("Enter student's full name: ")
new_dob = input("Enter date of birth (YYYY-MM-DD): ")

# Initialize empty grade dictionary
new_grades = {}
subjects = ["Math", "Science", "Art"]

for subject in subjects:
    score = int(input(f"Enter {subject} score: "))
    new_grades[subject] = score

comment = input("Enter teacher comment: ")

# Add to gradebook
gradebook[new_name] = {
    "dob": new_dob,
    "grades": new_grades,
    "comment": comment
}

print(f"\n✅ Added {new_name} to the gradebook!")