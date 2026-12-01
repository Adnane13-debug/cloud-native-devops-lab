from flask import Flask
import os, redis

app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379)

@app.route("/")
def index():
    n = r.incr("visites")
    return f"Cette page a été vue {n} fois. \n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
