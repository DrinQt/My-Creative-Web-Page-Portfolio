from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html', title="Home")

@app.route('/profile')
def profile():
    return render_template('profile.html', title="About Me")

@app.route('/contacts')
def contacts():
    return render_template('contacts.html', title="Contact")

@app.route('/works', methods=['GET', 'POST'])
def works():
    result = result_circle = result_triangle = result_upper = None

    if request.method == 'POST':
        if 'length' in request.form and 'width' in request.form:
            try:
                result = float(request.form['length']) * float(request.form['width'])
            except:
                result = "Invalid input!"
        elif 'radius' in request.form:
            try:
                r = float(request.form['radius'])
                result_circle = 3.1416 * r * r
            except:
                result_circle = "Invalid input!"
        elif 'base' in request.form and 'height' in request.form:
            try:
                result_triangle = 0.5 * float(request.form['base']) * float(request.form['height'])
            except:
                result_triangle = "Invalid input!"
        elif 'user_text' in request.form:
            result_upper = request.form['user_text'].upper()

    return render_template('works.html',
                           title="My Works",
                           result=result,
                           result_circle=result_circle,
                           result_triangle=result_triangle,
                           result_upper=result_upper)

if __name__ == "__main__":
    app.run(debug=True)
