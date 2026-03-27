# Interactive Student Analyzer

students = []

# Ask number of students
n = int(input("Enter number of students: "))

# Take input from user
for i in range(n):
    name = input("Enter student name: ")
    score = int(input("Enter student score: "))
    
    students.append({"name": name, "score": score})

# Extract scores
scores = [student["score"] for student in students]

# Analysis
average_score = sum(scores) / len(scores)
highest_score = max(scores)
lowest_score = min(scores)

# Output
print("\n--- Results ---")
print("Average score:", average_score)
print("Highest score:", highest_score)
print("Lowest score:", lowest_score)

print("\nStudent Details:")
for student in students:
    print(student["name"], "-", student["score"])

