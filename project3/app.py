from flask import Flask,request,redirect,url_for
app = Flask(__name__)
@app.route('/')
def home():
    return '''<center><h1>Hello user</h1><br>
    <h1>Use the give url for URL conversion</h1><br>
    <u1><li>/userage/&ltintvalue&gt</li><br>
    <li>/userheight/&ltfloatvalue&gt</li><br>
    <li>/username/&ltname&gt</li><br>
    <li>/userimg/&ltimgpath&gt</li><br>
    <li>/uniqueid/&ltuuidvalue&gt</li></u1><br>
    </center>'''
@app.route('/userage/<int:var>')
def userage(var):
    print(type(var))
    return f'User age is {var}'
@app.route('/userheight/<float:var>')
def userheight(var):
    print(type(var))
    return f'User height is {var}'
@app.route('/username/<name>')
def username(var):
    print(type(var))
    return f'User name is {var}'
@app.route('/userimg/<path:var>')
def userimg(filepath):
    print(type(filepath))
    return f'The given filepath {filepath}'
@app.route('/uniqueid/<uuid:var>')
def uniqueidtype(var):
    print(type(var))
    return f'The given unique id is {var}'
app.run(use_reloader=True)