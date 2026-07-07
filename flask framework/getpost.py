from flask import Flask, render_template,request

'''
it creates an instance of the Flask class. This instance is the WSGI application.
The first argument is the name of the application’s module or package.
If you are using a single module (as in this example), you should use __name__
so that Flask knows where to look for resources such as templates and static files.
'''

### WSGI APPLICATION ###    
app = Flask(__name__)


@app.route('/')
def home():
    return "<html><body><h1>Hello, Manas, this should work now.</h1></body></html>"

@app.route('/index', methods=['GET'])
def index():
    return render_template("index.html")


@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/form', methods=['GET','POST'])
def form():
    if request.method == 'POST':
        name = request.form.get('name')
        return f"Hello, {name}! Your form has been submitted."
    return render_template("form.html")


@app.route('/submit', methods=['GET','POST'])
def submit():
    if request.method == 'POST':
        name = request.form.get('name')
        return f"Hello, {name}! Your form has been submitted."
    return render_template("form.html")


if __name__ == "__main__":
    app.run(debug=True)
















