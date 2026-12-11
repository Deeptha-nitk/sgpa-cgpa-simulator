GRADE_POINTS = {
    "AA": 10,
    "AB": 9,
    "BB": 8,
    "BC": 7,
    "CC": 6,
    "CD": 5,
    "DD": 4,
    "FF": 0
}

def get_course_data():
    courses = []
    num_courses = int(input("How many courses did you take this semester? "))
    
    for i in range(num_courses):
        print(f"\n--- Course {i + 1} ---")
        name = input("Course Name (e.g., Engineering Physics): ").strip()
        credits = float(input("Course Credits (e.g., 3 or 4): "))
        
        while True:
            grade = input("Grade Earned (AA, AB, BB, BC, CC, CD, DD, FF): ").strip().upper()
            if grade in GRADE_POINTS:
                break
            print("Invalid grade! Please enter a valid grade from the list.")
            
        courses.append((name, credits, grade))
    return courses

def calculate_sgpa(courses):
    total_credits = 0
    total_weighted_points = 0
    
    print("\n" + "=" * 45)
    print("SEMESTER GRADE REPORT")
    print("=" * 45)
    
    for idx, (name, credits, grade) in enumerate(courses, start=1):
        points = GRADE_POINTS[grade]
        weighted = credits * points
        
        total_credits += credits
        total_weighted_points += weighted
        print(f"{idx}. {name} ({credits} cr) -> Grade: {grade} ({points} pts)")
        
    sgpa = round(total_weighted_points / total_credits, 2)
    print("-" * 45)
    print(f"Total Credits: {total_credits} | SGPA: {sgpa}")
    print("=" * 45)
    return sgpa, total_credits


sgpa_list = []
credits_list = []

sem_num = int(input("How many semesters do you want to calculate for? "))

for sem in range(1, sem_num + 1):
    print(f"\n>>> SEMESTER {sem} <<<")
    known = input(f"Do you already know Semester {sem}'s SGPA? (yes/no): ").strip().lower()
    
    if known == "yes":
        sgpa = float(input(f"Enter Semester {sem} SGPA: "))
        credits = float(input(f"Enter Semester {sem} Total Credits: "))
    else:
        my_courses = get_course_data()
        sgpa, credits = calculate_sgpa(my_courses)
        
    sgpa_list.append(sgpa)
    credits_list.append(credits)

total_weighted_points = 0
total_credits = 0

for s, c in zip(sgpa_list, credits_list):
    total_weighted_points += s * c
    total_credits += c

cgpa = round(total_weighted_points / total_credits, 2)

print("\n" + "=" * 45)
print(f"FINAL CGPA ({sem_num} Semesters): {cgpa}")
print("=" * 45)


