from flask import Flask, request, jsonify
import redis
import psycopg2
import os

app = Flask(__name__)

# Connect to Redis
redis_client = redis.StrictRedis(host='redis', port=6379, db=0)

# Connect to Postgres
conn = psycopg2.connect(
    host="db",
    database=os.getenv("POSTGRES_DB"),
    user=os.getenv("POSTGRES_USER"),
    password=os.getenv("POSTGRES_PASSWORD")
)
cur = conn.cursor()

@app.route('/')
def home():
    redis_client.incr('hits')
    count = redis_client.get('hits').decode('utf-8')
    return jsonify(message=f'Hello from Flask! Redis count = {count}')

@app.route('/add', methods=['POST'])
def add_user():
    name = request.json['name']
    cur.execute("INSERT INTO users (name) VALUES (%s)", (name,))
    conn.commit()
    return jsonify(message=f'User {name} added!')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
