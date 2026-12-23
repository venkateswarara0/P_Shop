from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Shop"

@app.route("/login")
def login():
    return "Successfully Loggedin"

@app.route("/products")
def products():
    return "Products coming soon"

@app.route("/cart")
def cart():
    return "cart coming soon"

if __name__ == "__main__":
    app.run(debug=True)