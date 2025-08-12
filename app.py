from flask import Flask, render_template, redirect, url_for, flash
from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, Optional

app = Flask(__name__)
app.secret_key = "supersecretkey"  # CSRF protection

# Feedback Form
class FeedbackForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    email = StringField("Email (optional)", validators=[Optional(), Email()])
    message = TextAreaField("Message", validators=[DataRequired(), Length(min=10, message="Message must be at least 10 characters long.")])
    submit = SubmitField("Send Feedback")

@app.route("/", methods=["GET", "POST"])
def feedback():
    form = FeedbackForm()
    if form.validate_on_submit():
        flash("Thank you for your feedback!", "success")
        return redirect(url_for("feedback"))
    return render_template("feedback.html", form=form)

if __name__ == "__main__":
    app.run(debug=True)
