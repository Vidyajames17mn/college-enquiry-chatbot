from flask import Flask, render_template, request
import json

app = Flask(__name__)

with open('intents.json') as file:
    intents = json.load(file)

def get_response(user_input):
    user_input = user_input.lower()
    for intent in intents["intents"]:
        for pattern in intent["patterns"]:
            if pattern in user_input:
                return intent["responses"][0]
    return "Sorry, I can help with admissions, fees, and courses."

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""
    if request.method == "POST":
        user_input = request.form["msg"]
        response = get_response(user_input)
    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)
