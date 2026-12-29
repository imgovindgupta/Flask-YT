from flask import Flask

app = Flask(__name__)
# __name__ is a special variable automatically created by Python that stores the name of the current module.

@app.route("/")
def home():
    return "Hello My Flask"

if __name__ == "__main__": # It is a conditional statement that checks whether the current Python file is being executed directly.
    app.run(debug = True) # This is the actual line responsible for starting the Flask development server and keeping it running.