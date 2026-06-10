from flask import Flask
import socket

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()
    return f"Hello, this is from Container: {hostname}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
