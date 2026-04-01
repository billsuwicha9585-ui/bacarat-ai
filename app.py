from flask import Flask, request, jsonify

app = Flask(__name__)

def predict_ai(data):
    b = data.count('B')
    p = data.count('P')
    return {
        "Banker": b/len(data),
        "Player": p/len(data)
    }

@app.route('/predict', methods=['POST'])
def predict():
    history = request.json.get("history")
    return jsonify(predict_ai(history))

app.run(host='0.0.0.0', port=10000)
