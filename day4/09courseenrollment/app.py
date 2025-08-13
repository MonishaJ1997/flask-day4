from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # change in production

# --- Course Enrollment Form ---
class CourseEnrollmentForm(FlaskForm):
    student_name = StringField("Student Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email address")])
    course = SelectField("Course", choices=[
        ('python', 'Python Programming'),
        ('data_science', 'Data Science'),
        ('web_dev', 'Web Development'),
        ('uiux', 'UI/UX Design')
    ], validators=[DataRequired(message="Please select a course")])
    age = IntegerField("Age", validators=[
        DataRequired(message="Age is required"),
        NumberRange(min=18, max=60, message="Age must be between 18 and 60")
    ])
    submit = SubmitField("Enroll")

@app.route("/", methods=["GET", "POST"])
def enroll():
    form = CourseEnrollmentForm()
    if form.validate_on_submit():
        flash(f"Hi {form.student_name.data}, you enrolled in {form.course.data}!", "success")
        return redirect(url_for("enroll"))
    return render_template("enroll.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
