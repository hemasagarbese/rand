from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "🚀 Deployed on Microsoft Azure!"

if __name__ == "__main__":
    app.run()