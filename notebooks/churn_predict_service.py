
import numpy as np

def predict_single(penguin, dv, scaler, model):

    categorical = [{
        'island': penguin['island'],
        'sex': penguin['sex']
    }]

    numerical = [[
        penguin['bill_length_mm'],
        penguin['bill_depth_mm'],
        penguin['flipper_length_mm'],
        penguin['body_mass_g']
    ]]

    x_cat = dv.transform(categorical)
    x_num = scaler.transform(numerical)

    features = np.column_stack((x_num, x_cat))

    prediction = model.predict(features)

    return prediction[0]
