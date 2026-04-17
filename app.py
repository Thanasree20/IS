from flask import Flask, request

app = Flask(__name__)

claims = []

@app.route('/')
def home():
    return "Insurance v1 Running"

@app.route('/add', methods=['POST'])
def add_claim():
    data = request.json
    claims.append(data)
    return {"message": "Claim added"}
@app.route('/view')
def view():
    return {"claims": claims}

app.run(host='0.0.0.0', port=5000)