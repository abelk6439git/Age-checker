# app.py
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    message = None                     # <-- nothing on first load
    if request.method == 'POST':
        try:
            name = request.form['name'].strip()
            age  = int(request.form['age'])
            if not name:
                message = "Please enter a name."
            elif age >= 18:
                message = f"Welcome, {name}! You are an adult."
            else:
                message = f"Sorry, {name}, you are underage."
        except (ValueError, KeyError):
            message = "Please fill in both fields correctly."

    # pass the submitted values back to the template
    return render_template(
        'index.html',
        message=message,
        name=request.form.get('name', ''),
        age=request.form.get('age', '')
    )

@app.route('/check', methods=['GET', 'POST'])
def check_age():
    # same logic as above – you can delete one of the routes if you only need one
    return home()   # reuse the same function

if __name__ == '__main__':
    app.run(debug=True)