from flask import Flask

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
    return "Hello, Manas, this should work now."

@app.route('/index')
def index():
    return "welcome to the index page."

if __name__ == "__main__":
    app.run(debug=True)
















