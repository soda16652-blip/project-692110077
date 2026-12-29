from flask import Flask, render_template, request

app = Flask(__name__)


# Build the welcome text from the first and last name.
def make_welcome(first, last):
    return f"Welcome, {first} {last}!"


# Build the school email address from the student ID.
def make_school_email(student_id):
    return f"{student_id}@school.ac.th"


# NO 1
@app.route("/hello")
def hello():
    return "Hello, Flask!"


# NO 2
@app.route("/about")
def about():
    return "Student Directory, version 1"


# NO 3
@app.route("/")
def home():
    return render_template("home.html")


# NO 4
@app.route("/register")
def register():
    return render_template("register.html")


# NO 4
@app.route("/students")
def students():
    return render_template("students.html")


# NO 4
@app.route("/profile")
def profile():
    return render_template("profile.html")


@app.route("/welcome", methods=["POST"])
def welcome():
    first = request.form.get("first_name")
    last = request.form.get("last_name")
    email = request.form.get("email")
    student_id = request.form.get("student_id")
    message = make_welcome(first, last)
    school_email = make_school_email(student_id)
    return render_template("welcome.html",
                           message=message,
                           student_id=student_id,
                           email=email,
                           school_email=school_email)


if __name__ == "__main__":
    app.run(debug=True)