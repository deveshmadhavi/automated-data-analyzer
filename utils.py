import csv


def load_data(filepath):
    with open(filepath, "r") as file:
        reader = csv.DictReader(file)
        data = list(reader)

    return data

def calculate_average(data):
    total = 0

    for student in data:
        total += float(student["Score"])

    average = total / len(data)

    return average

def get_top_performers(data):
    top_students = []

    for student in data:
        score = float(student["Score"])

        if score >= 80:
            top_students.append(student)

    return top_students

def identify_at_risk(data):
    at_risk = []

    for student in data:
        score = float(student["Score"])
        attendance = float(student["Attendance"])

        if score < 40 or attendance < 75:
            at_risk.append(student)

    return at_risk

def calculate_department_averages(data):
    department_scores = {}

    for student in data:
        department = student["Department"]
        score = float(student["Score"])

        if department not in department_scores:
            department_scores[department] = []

        department_scores[department].append(score)

    department_averages = {}

    for department in department_scores:
        scores = department_scores[department]
        average = sum(scores) / len(scores)

        department_averages[department] = average

    return department_averages