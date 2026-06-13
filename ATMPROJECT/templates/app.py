from flask import Flask, render_template,url_for, redirect,request,make_response
From datetime import datetime
userdata = {}
statments={}
app = Flask(__name__)
@app.route('/',methods=['GET'. 'POST'])
def register():
    if request.method == 'POST':
        print(request.form)
        username = request.form['username']
        useremail = request.form['useremail']
        password = request.form['password']
        pin_no = request.form['pin_no']
        if useremail not in userdata:
            userdata[useremail] = {'username': username, 
            'Userpassword': userpassword, 'Userpinno': user_pinno}
            print(userdata)
            if useremail not in statments:
                statments[useremail] = {'deposit_statement': [], 'withdraw_statment': []}
            return 'User registered successfully'
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.cookies.get('UserId') == 'POST':
        useremail = request.cookies.get('useremail')
        if request.method == 'POST':
            deposit_amount = float(request.form['deposit_amount'])
            if deposit_amount <= 50000:
                if deposit_amount > 0:
                    statments[useremail]['deposit_statement'].append({'amount': deposit_amount, 'date': datetime.now()})
                    return 'Deposit successful'

app.run(debug=True,use_reloader=True)