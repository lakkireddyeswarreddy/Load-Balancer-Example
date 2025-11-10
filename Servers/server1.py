from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"Message" : "Hello From Server 1."})

app.run(port=1504)