from flask import Flask, request, redirect, url_for

app = Flask(__name__)

@app.route('/')
def home():
    return "Priya"
@app.route('/largest3num')
def largest3num():

    a = int(request.args.get['num1'])
    b = int(request.args.get['num2'])
    c = int(request.args.get['num3'])
    if a>b and a>c:
        return f'{a} is largerthan {b},{c}'
    elif b>c:
        return f'{b} is largerthan {a},{c}'
    else:        
        return f'{c} is largerthan {a},{b}'
@app.route('/result')
def result():
    marks = int(request.args['marks'])
    marks2 = int(request.args['marks2'])
    if marks >= 35:
        return redirect(url_for('studentpassed', marks=marks,marks2=marks2))
    else:
        return redirect(url_for('studentfailed', marks=marks,marks2=marks2))
@app.route('/studentpassed/<marks>/<marks2>')
def studentpassed(marks,marks2):
    return f'Your passed the exam with {marks},{marks2}'
@app.route('/studentfailed/<marks>/<marks2>')
def studentfailed(marks,marks2):

    return f'Sorry, you have failed the exam with {marks},{marks2}'
app.run(use_reloader=True)