from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/hello')
def hello():
    return "Hello from backend!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)