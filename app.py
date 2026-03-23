from flask import Flask, request, jsonify
import random

app = Flask(__name__)

@app.route('/', methods=['POST'])
def predict():
    return jsonify({"result": random.randint(0, 1)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
