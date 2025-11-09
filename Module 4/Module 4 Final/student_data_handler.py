import csv
from Student import Student
#It converts the student file into a format that Python can read.

class StudentDataHandler:

    def read_students(self, filepath):
        students = []
        with open(filepath, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                student = Student(row["id"], row["name"], row["score"], row["special_needs"])
                students.append(student)
        return students

    def write_csv(self, filename, students):
        fieldnames = ["id", "name", "score", "special_needs", "disabled", "weight"]
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for s in students:
                writer.writerow({
                    "id": s.id,
                    "name": s.name,
                    "score": s.score,
                    "special_needs": s.special_needs,
                    "disabled": s.disabled,
                    "weight": s.weight
                })
