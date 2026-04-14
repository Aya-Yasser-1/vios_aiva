from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simulated user balance (later replace with DB/API)
USER_BALANCE = 10.9

@app.route('/')
def home():
    return render_template('index.html', balance=USER_BALANCE)

@app.route('/recharge', methods=['POST'])
def recharge():
    data = request.json
    amount = float(data.get("amount", 0))
    phone = data.get("phone")

    return jsonify({
        "status": "success",
        "message": f"Recharge {amount} EGP to {phone} successful"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)