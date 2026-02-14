from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    message = "Chúc em một ngày Valentine thật ngọt ngào ❤️"
    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)