from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello Railway!"

# Only needed if running locally with python main.py
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)