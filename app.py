from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Shop"

@app.route("/login")
def login():
    return "Login coming soon"

@app.route("/products")
def products():
    return "Products coming soon"

@app.route("/cart")
def cart():
    return "cart coming soon"

@app.route("/index")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)