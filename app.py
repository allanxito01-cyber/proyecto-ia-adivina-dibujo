from flask import Flask, request, jsonify, render_template
import tensorflow as tf
import numpy as np
import cv2
import base64

app = Flask(__name__)

# Cargar el modelo que descargaste de Colab
modelo = tf.keras.models.load_model('modelo_adivina_dibujo.h5')
categorias = ['manzana', 'carro', 'reloj', 'sol', 'taza']

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predecir', methods=['POST'])
def predecir():
    data = request.get_json()
    
    # 1. Decodificar la imagen enviada desde el canvas web
    img_data = base64.b64decode(data['imagen'].split(',')[1])
    nparr = np.frombuffer(img_data, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_GRAYSCALE)
    
    # 2. Preprocesamiento (Redimensionar a 28x28 e invertir colores)
    img_resized = cv2.resize(img, (28, 28))
    img_invertida = cv2.bitwise_not(img_resized) # Fondo negro, trazo blanco
    img_array = img_invertida.astype('float32') / 255.0
    img_array = img_array.reshape(1, 28, 28, 1)

    # 3. Predicción
    prediccion = modelo.predict(img_array, verbose=0)
    
    # 4. Extraer las 3 predicciones con mayor confianza
    top_3_idx = np.argsort(prediccion[0])[-3:][::-1]
    resultados = [{"categoria": categorias[i], "confianza": float(prediccion[0][i])*100} for i in top_3_idx]
    
    return jsonify(resultados)

if __name__ == '__main__':
    app.run(debug=True, port=5000)