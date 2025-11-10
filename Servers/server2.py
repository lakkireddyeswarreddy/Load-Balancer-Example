from flask import Flask, jsonify
import json

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"Message" : "Hello From Server 2."})

app.run(port=2002)