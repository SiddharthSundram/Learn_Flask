## Flask app routing

from flask import Flask, redirect, render_template ,request, url_for,jsonify

##create a simple flask app
app = Flask(__name__)

@app.route('/',methods=['GET'])
def welcome():
    return '<h1>Welcome to the Flask app!</h1>'

@app.route('/index', methods=['GET'])
def index():
    return '<h1>This is the index page.</h1>'

@app.route('/success/<int:score>')
def success(score):
    return f'<h1>This is the success page. Your score is {score}.</h1>'

@app.route('/fail/<int:score>')
def fail(score):
    return f'<h1>This is the fail page. Your score is {score}.</h1>'


@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'GET':
        # Render the form
        return render_template('form.html')
    else:
        maths = float(request.form.get('maths'))
        science = float(request.form.get('science'))
        history = float(request.form.get('history'))

        # Simple evaluation logic
        average_marks = (maths + science + history) / 3
        if average_marks >= 50:
            res="success"
        else:
            res="fail"
        return redirect(url_for(res, score=average_marks))
    
    
@app.route('/api', methods=['POST'])
def calculate_sum():
    data = request.get_json()
    a_val = float(dict(data)['a'])
    b_val = float(dict(data)['b'])
    c_val = float(dict(data)['c'])
    return jsonify({"sum": a_val + b_val + c_val})

if __name__ == "__main__":
    app.run(debug=True)