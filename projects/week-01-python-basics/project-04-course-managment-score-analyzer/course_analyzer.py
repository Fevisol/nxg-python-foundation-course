# ==================================================
# NXG Course Management & Student Score Analyzer
# ==================================================
# PART A: COURSE MANAGEMENT
# --------------------------------------------------
# Create a list of five courses
courses = [
    "Python Programming",
    "Web Development",
    "Database Management",
    "Cybersecurity",
    "Data Analysis"
]

# Display the original course list
print("\nOriginal Course List:")
print(courses)

# Display the third course
print("\nThird Course:", courses[2])

# Add a sixth course
courses.append("Artificial Intelligence")
print("\nCourse Added: Artificial Intelligence")

# Remove the first course
removed_course = courses.pop(0)
print("Course Removed:", removed_course)

# Sort courses alphabetically
courses.sort()

# Display the updated course list
print("\nCourses in Alphabetical Order:")
print(courses)

# Display the total number of available courses
print("\nTotal Available Courses:", len(courses))


# --------------------------------------------------
# PART B: STUDENT SCORE ANALYZER
# --------------------------------------------------


# Create a list of five student scores
scores = input("Please enter the score separated by comma:").split(",")
scores = int(scores)
# Display student scores
print("\nStudent Scores:", scores)

# Calculate score statistics
highest_score = max(scores)
lowest_score = min(scores)
total_score = sum(scores)
average_score = sum(scores) / len(scores)

# Display the professional score report

print("Number of Students :", len(scores))
print("Highest Score      :", highest_score)
print("Lowest Score       :", lowest_score)
print("Total Score        :", total_score)
print("Average Score      :", round(average_score, 2))


