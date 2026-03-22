name = input("Enter Your Name Please: ")
num_of_courses = int(input("Enter number of courses: "))
courses_unit = []
quality_grades = []
credit_scores = []
for i in range(num_of_courses):
    subject = input("Enter Course Name: ")
    course_unit = int(input("Enter Course Credit Unit: "))
    courses_unit.append(course_unit)
    grades = input("Enter Grade: ")
    if grades.lower() == "a":
        grade = 5
    elif grades.lower() == "b":
        grade = 4
    elif grades.lower() == "c":
        grade = 3
    elif grades.lower() == "d":
        grade = 2
    elif grades.lower() == "e":
        grade = 1
    else: 
        grade = 0
    quality_grades.append(grade)
    credit_score = course_unit * grade
    credit_scores.append(credit_score)
overall_cu = sum(credit_scores)
total_credit_unit = sum(courses_unit)
total_quality_grade = sum(quality_grades)
gpa = float(overall_cu/total_credit_unit)

print("Name: ", name)
print("Total Credit Units: ",total_credit_unit  )
print("Total Points Accumulated: ", overall_cu)
print(f"GPA: {gpa:.2f}")