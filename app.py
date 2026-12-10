from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"

# Sample student attendance records (demo data).
students = [
    {"name": "Rahul Sharma", "department": "CSE-AI", "roll": "101", "subject": "Python Programming", "total": 40, "attended": 34},
    {"name": "Ayesha Khan", "department": "CSE-AI", "roll": "102", "subject": "Data Structures", "total": 40, "attended": 28},
    {"name": "Arjun Das", "department": "CSE", "roll": "103", "subject": "Computer Organization", "total": 36, "attended": 30},
    {"name": "Priya Singh", "department": "CSE-AI", "roll": "104", "subject": "Python Programming", "total": 40, "attended": 25},
]


def attendance_percentage(attended, total):
    return round((attended / total) * 100, 2) if total > 0 else 0


def get_eligibility(percentage):
    return "Eligible" if percentage >= 75 else "Not Eligible"


def prepare_student(record):
    percentage = attendance_percentage(record["attended"], record["total"])
    return {**record, "percentage": percentage, "eligibility": get_eligibility(percentage)}


@app.route("/")
def index():
    records = [prepare_student(s) for s in students]
    count = len(records)
    eligible = sum(s["eligibility"] == "Eligible" for s in records)
    average = round(sum(s["percentage"] for s in records) / count, 2) if count else 0
    return render_template("index.html", students=records, total_students=count,
                           eligible_count=eligible, average=average)


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    department = request.form.get("department", "").strip()
    roll = request.form.get("roll", "").strip()
    subject = request.form.get("subject", "").strip()
    try:
        total = int(request.form.get("total", "0"))
        attended = int(request.form.get("attended", "-1"))
    except ValueError:
        flash("Total and attended classes must be whole numbers.", "error")
        return redirect(url_for("index"))

    if not all([name, department, roll, subject]):
        flash("Please complete all student and subject details.", "error")
    elif total <= 0 or attended < 0 or attended > total:
        flash("Invalid attendance. Attended classes must be between 0 and total classes.", "error")
    elif any(s["roll"].lower() == roll.lower() and s["subject"].lower() == subject.lower() for s in students):
        flash("This roll number already has a record for that subject.", "error")
    else:
        students.append({"name": name, "department": department, "roll": roll,
                         "subject": subject, "total": total, "attended": attended})
        flash("Attendance record added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:record_index>", methods=["POST"])
def delete_student(record_index):
    if 0 <= record_index < len(students):
        removed = students.pop(record_index)
        flash(f"Record for {removed['name']} was deleted.", "success")
    else:
        flash("Record not found.", "error")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
