from flask import Flask, render_template, flash, redirect, url_for
from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'  # Change in production

# --- RSVP Form ---
class RSVPForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(message="Name is required")])
    email = StringField("Email", validators=[DataRequired(), Email(message="Invalid email address")])
    will_attend = BooleanField("I will attend")
    submit = SubmitField("Submit RSVP")

@app.route("/", methods=["GET", "POST"])
def rsvp():
    form = RSVPForm()
    if form.validate_on_submit():
        if form.will_attend.data:
            flash(f"Thanks {form.name.data}, see you at the event!", "success")
        else:
            flash("Sorry to miss you", "warning")
        return redirect(url_for("rsvp"))
    return render_template("rsvp.html", form=form)

if __name__ == "__main__":
    app.run(debug=False)
