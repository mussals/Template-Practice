from flask import Flask, render_template, request, redirect, url_for
app = Flask(__name__)
app.secret_key = 'top-secret'
@app.route('/')
def index():
	return redirect(url_for('profile'))
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'POST':
        Name = request.form['Name']
        Favorite_season = request.form['Favorite_season']
        Age = request.form['Age']
        Comments = request.form['Comments']
        Zodiac_sign = request.form['Zodiac_sign']
        In_school = request.form.get('In_school') == 'yes'
        # Validation
        if not Name or not Favorite_season or not Age or not Zodiac_sign:
            error = "Please fill in all required fields"
            return render_template('profileForm.html', error=error)
        return render_template(
            'profileSuccess.html',
            Name=Name,
            Favorite_season=Favorite_season,
            Age=Age,
            Comments=Comments,
            Zodiac_sign=Zodiac_sign,
            In_school=In_school
    )
    # Handle GET requests or initial form display
    # If method is GET or form not submitted, show the form
    if request.method == 'GET':
        return render_template('profileForm.html')
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        rating = request.form['rating']
        feedback = request.form['feedback']
        # Validation
        if not rating:
            error = "Please fill in all required fields"
            return render_template('feedbackForm.html', error=error)
        return render_template(
            'feedbackSuccess.html',
            rating=rating,
            comments=feedback
        )
    # Handle GET requests or initial form display
    if request.method == 'GET':
        return render_template('feedbackForm.html')

