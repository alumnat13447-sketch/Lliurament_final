
import requests

servidores = {
    'Regresión logística': 'http://127.0.0.1:8001/predict',
    'SVM': 'http://127.0.0.1:8002/predict',
    'Árbol de decisión': 'http://127.0.0.1:8003/predict',
    'KNN': 'http://127.0.0.1:8004/predict'
}

pinguinos = [
    {
        'island': 'Torgersen',
        'sex': 'Male',
        'bill_length_mm': 39.1,
        'bill_depth_mm': 18.7,
        'flipper_length_mm': 181,
        'body_mass_g': 3750
    },
    {
        'island': 'Biscoe',
        'sex': 'Female',
        'bill_length_mm': 50.0,
        'bill_depth_mm': 15.3,
        'flipper_length_mm': 220,
        'body_mass_g': 5550
    }
]

for i, pinguino in enumerate(pinguinos, 1):
    print(f'\nPINGÜINO {i}')

    for nombre, url in servidores.items():
        respuesta = requests.post(url, json=pinguino)
        print(nombre, respuesta.status_code, respuesta.json())
