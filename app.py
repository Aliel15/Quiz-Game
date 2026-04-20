from flask import Flask, render_template, request
import random

app = Flask(__name__)

secret_number = random.randint(1, 100)
count = 0

@app.route("/", methods=["GET", "POST"])
def home():
    global count, secret_number
    message = ""

    if request.method == "GET":
        secret_number = random.randint(1, 100)
        count = 0
    elif request.method == "POST":
        try:
            user_input = int(request.form["guess"])

            if 0 < user_input <= 100:
                count += 1

                if user_input > secret_number:
                    message = "Too high!"
                elif user_input < secret_number:
                    message = "Too low!"
                else:
                    message = f"Correct! Attempts: {count}"
            else:
                message = "Invalid number"

        except:
            message = "Enter a valid number"

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)