from itertools import count
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Student records stay in memory while the app is running.
students = []
student_ids = count(1)


@app.route("/", methods=["GET", "POST"])
def home():
    fields = ["name", "roll_number", "grade", "email"]
    values = {field: "" for field in fields}
    error = None

    if request.method == "POST":
        values = {
            field: request.form.get(field, "").strip()
            for field in fields
        }

        if not all(values.values()):
            error = "Please fill in every field."
        elif any(
            student["roll_number"].lower() == values["roll_number"].lower()
            for student in students
        ):
            error = "That roll number is already in the list."
        else:
            student = {"id": next(student_ids), **values}
            students.append(student)
            print("Student information:", student, flush=True)
            return redirect(url_for("home"))

    return render_template(
        "index.html",
        students=students,
        values=values,
        error=error,
    )


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    students[:] = [
        student for student in students
        if student["id"] != student_id
    ]
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)