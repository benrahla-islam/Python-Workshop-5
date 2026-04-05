from flask import Flask, render_template, request, redirect, url_for
from models import BankAccount

app = Flask(__name__)

# Start with a dummy account for testing.
account = BankAccount("Workshop Student", 1000)

@app.route("/")
def index():
    """TODO: Render 'index.html' and pass the account object."""
    return "Welcome to the Bank of Python!"

@app.route("/deposit", methods=["POST"])
def deposit():
    """TODO: Extract the amount from request.form and update the account."""
    pass

if __name__ == "__main__":
    # Challenge: Enable debug mode so the server restarts when you change your code.
    app.run()
