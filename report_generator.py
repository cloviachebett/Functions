def calculate_average(backend, frontend, design):
    total = backend + frontend + design
    return total / 3

def get_grade(backend, frontend, design):
    average = calculate_average(backend, frontend, design)
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "E"

def calculate_report(name, backend, frontend, design):
    avg = calculate_average(backend, frontend, design)
    grade = get_grade(backend, frontend, design)
    report = {
        "name": name,
        "backend": backend,
        "frontend": frontend,
        "design": design,
        "average": avg,
        "grade": grade
    }
    return report

name = input("Enter student name: ")
backend = int(input("Enter backend marks: "))
frontend = int(input("Enter frontend marks: "))
design = int(input("Enter design marks: "))

final_report = calculate_report(name, backend, frontend, design)
print(final_report)
