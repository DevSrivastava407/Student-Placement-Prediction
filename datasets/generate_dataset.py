# Import required libraries
import pandas as pd
import numpy as np

# Same random data every time
np.random.seed(42)

# Number of students
num_students = 500

# Generate random student data
semester_percentage = np.random.randint(50, 96, num_students)

cgpa = np.round(np.random.uniform(5.0, 10.0, num_students), 2)

coding_score = np.random.randint(30, 101, num_students)

softskill_score = np.random.randint(30, 101, num_students)

internship = np.random.choice(["Yes", "No"], num_students)

projects = np.random.randint(0, 6, num_students)

backlogs = np.random.randint(0, 4, num_students)

# Target column
placement = []

for i in range(num_students):

    score = 0

    # Semester Percentage
    if semester_percentage[i] >= 70:
        score += 2

    # CGPA
    if cgpa[i] >= 7:
        score += 2

    # Coding
    if coding_score[i] >= 70:
        score += 2

    # Soft Skills
    if softskill_score[i] >= 70:
        score += 2

    # Internship
    if internship[i] == "Yes":
        score += 1

    # Projects
    if projects[i] >= 2:
        score += 1

    # Backlogs
    if backlogs[i] == 0:
        score += 1

    # Final Placement
    if score >= 7:
        placement.append("Yes")
    else:
        placement.append("No")


# Create DataFrame
df = pd.DataFrame({
    "Semester_Percentage": semester_percentage,
    "CGPA": cgpa,
    "Coding_Score": coding_score,
    "SoftSkill_Score": softskill_score,
    "Internship": internship,
    "Projects": projects,
    "Backlogs": backlogs,
    "Placement": placement
})

# Save CSV
df.to_csv("datasets/student_placement_dataset.csv", index=False)

print("Dataset Generated Successfully!")
print(df.head())