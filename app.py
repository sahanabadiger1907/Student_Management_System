from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

DATABASE = "students.db"


# Login
@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "1234":
            return render_template("dashboard.html")

        else:
            return "Invalid Username or Password!"

    return render_template("login.html")


# Dashboard
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# Add Student
@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]
        email = request.form["email"]

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, age, course, email)
        )

        connection.commit()
        connection.close()

        return "Student added successfully!"

    return render_template("add_student.html")


# View Students
@app.route("/view_students")
def view_students():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    connection.close()

    return render_template("view_students.html", students=students)


# Search Student
@app.route("/search_student", methods=["GET", "POST"])
def search_student():

    students = []

    if request.method == "POST":

        name = request.form["name"]

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM students WHERE name LIKE ?",
            ('%' + name + '%',)
        )

        students = cursor.fetchall()

        connection.close()

    return render_template("search_student.html", students=students)


# Update Student
@app.route("/update_student", methods=["GET", "POST"])
def update_student():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Edit button click ಮಾಡಿದಾಗ
    if request.method == "GET":

        student_id = request.args.get("id")

        if student_id:

            cursor.execute(
                "SELECT * FROM students WHERE id=?",
                (student_id,)
            )

            student = cursor.fetchone()

            connection.close()

            return render_template(
                "update_student.html",
                student=student
            )

        connection.close()

        return render_template(
            "update_student.html",
            student=None
        )

    # Update button submit ಮಾಡಿದಾಗ
    if request.method == "POST":

        student_id = request.form["id"]
        name = request.form["name"]
        age = request.form["age"]
        course = request.form["course"]
        email = request.form["email"]

        cursor.execute(
            "UPDATE students SET name=?, age=?, course=?, email=? WHERE id=?",
            (name, age, course, email, student_id)
        )

        connection.commit()
        connection.close()

        return "Student updated successfully!"


# Delete Student
@app.route("/delete_student", methods=["GET", "POST"])
def delete_student():

    if request.method == "GET":

        student_id = request.args.get("id")

        if student_id:

            connection = sqlite3.connect(DATABASE)
            cursor = connection.cursor()

            cursor.execute(
                "DELETE FROM students WHERE id=?",
                (student_id,)
            )

            connection.commit()
            connection.close()

            return "Student deleted successfully!"

        return render_template("delete_student.html")


    if request.method == "POST":

        student_id = request.form["id"]

        connection = sqlite3.connect(DATABASE)
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

        connection.commit()
        connection.close()

        return "Student deleted successfully!"
# Run Application
if __name__ == "__main__":
    app.run(debug=True)