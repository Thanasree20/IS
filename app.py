from flask import Flask, request

app = Flask(__name__)
claims = []

@app.route('/')
def home():
    return "Insurance v3 Running"

@app.route('/add', methods=['POST'])
def add_claim():
    data = request.json
    claims.append(data)
    return {"message": "Claim added"}

@app.route('/view', methods=['GET'])
def view_claims():
    return {"claims": claims}

@app.route('/update/<int:index>', methods=['PUT'])
def update_claim(index):
    data = request.json
    claims[index]['status'] = data.get('status', 'Updated')
    return {"message": "Claim updated"}

app.run(host='0.0.0.0', port=5000)