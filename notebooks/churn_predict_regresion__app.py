
import pickle
import os
from flask import Flask, jsonify, request
from churn_predict_service import predict_single

app = Flask('penguin-predict')

# Ruta absoluta de la carpeta models
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'models', 'logistic_regression.pck')

# Cargar modelo
with open(MODEL_PATH, 'rb') as f:
    dv, scaler, model = pickle.load(f)


@app.route('/predict', methods=['POST'])
def predict():

    penguin = request.get_json()

    prediction = predict_single(penguin, dv, scaler, model)

    return jsonify({
        'prediction': str(prediction)
    })


if __name__ == '__main__':
    app.run(debug=True, port=8001)
