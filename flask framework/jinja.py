from flask import Flask, render_template,request

'''
 {{...}} expressions to print variables and values
 {%...%} statements to control logic
 {#...#} comments that are not rendered in the template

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

## VARIABLE RULE
@app.route('/success/<int:score>')
def success(score):
    if score >= 50:
        res = "PASS"
    else:
        res = "FAIL"
    return render_template("result.html", results=res)    


@app.route('/successresults/<int:score>')
def success_results(score):
    if score >= 50:
        res = "PASS"
    else:
        res = "FAIL"

    exp={'score':score,'result':res}

    return render_template("result1.html", results=exp)    


## if condition
@app.route('/successif/<int:score>')
def successif(score):
    
    return render_template("result.html", results=score)    



if __name__ == "__main__":
    app.run(debug=True)
















