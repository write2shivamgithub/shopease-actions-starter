import os
from flask import Flask, jsonify
import redis

app = Flask(__name__)

PRICES = {"laptop": 55000, "headphones": 2500, "keyboard": 1200}

def get_cache():
    return redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379,
                       socket_connect_timeout=2, decode_responses=True)

@app.route("/health")
def health():
    return jsonify(status="ok", service="shopease-api",
                   version=os.getenv("APP_VERSION", "dev"))

@app.route("/price/<item>")
def price(item):
    if item not in PRICES:
        return jsonify(error="unknown item"), 404
    return jsonify(item=item, price=PRICES[item], currency="INR")
