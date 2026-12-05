from flask import Flask, request
import os

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Cybersecurity Learning Demo</h2>
    <p>This is an educational networking demonstration.</p>
    <p>No device information is collected automatically.</p>
    """

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )
