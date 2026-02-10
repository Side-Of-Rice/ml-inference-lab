from flask import Flask, request, jsonify
import joblib  # or pickle, if you have a model file

app = Flask(__name__)

# Optional: load a pre-trained model
# model = joblib.load('model.pkl')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    # For demonstration, we can do a simple logic or actually call model.predict
    # prediction = model.predict([data['features']])
    # Return a mock or real prediction
    prediction = "mock_prediction"
    return jsonify({"prediction": prediction})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)