def calculate_grade(score):
    if score >=85:
         return "A"
    elif score >= 75:
         return "B"
    elif score >= 65: 
        return "C"
    elif score >= 50:
         return "D"
    else: 
        return "F"

    students = [
        {"name": "Joy", "score": 95},
        {"name": "Peace", "score": 80},
        {"name": "Favour", "score": 46},
        {"name": "Faith", "score": 74},
        {"name": "Lisa", "score": 55},
    ]

    print ("---Student Report Card ---")
    for student in students:
       grade = calculate_grade(student["score"])
       print(f"Student: {student['name']} |Score: {student['score']} | Grade: {grade}")