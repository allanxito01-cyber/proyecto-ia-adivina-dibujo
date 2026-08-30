Proyecto Final: Adivina mi Dibujo
Este repositorio contiene el código fuente y el modelo entrenado para el Proyecto Final Individual de Inteligencia Artificial (Modalidad Online), correspondiente al Proyecto 1: "Adivina mi Dibujo".
Descripción del Sistema
El sistema es una aplicación web interactiva que utiliza una Red Neuronal Convolucional (CNN) construida con TensorFlow y Keras. Permite a los usuarios dibujar en un lienzo (canvas) mientras el modelo predice en tiempo real la categoría del dibujo. El modelo fue entrenado con el dataset público Quick, Draw! de Google.
Categorías soportadas:
Manzana (Apple)
Carro (Car)
Reloj (Clock)
Sol (Sun)
Taza (Cup)
Arquitectura del Proyecto
Modelo (Backend): Red Convolucional (CNN) en Python entrenada para clasificar imágenes de 28x28 píxeles. El modelo exportado se encuentra en modelo_adivina_dibujo.h5.
Servidor (API): Desarrollado con Flask, recibe las imágenes base64 desde el cliente, las procesa con OpenCV y devuelve las predicciones utilizando el modelo cargado.
Interfaz (Frontend): Archivo HTML puro estilizado con Tailwind CSS, con un script en JavaScript que envía los trazos al servidor mediante fetch en intervalos regulares de 500 ms.
Requisitos Previos
Para ejecutar este proyecto en tu máquina local, necesitas tener instalado:
Python 3.8 o superior.
pip (gestor de paquetes de Python).
Instrucciones de Instalación y Ejecución
Paso 1: Clonar el repositorio
git clone [http://127.0.0.1:5000/]
cd Proyecto_IA
Paso 2: Instalar dependencias
Se recomienda utilizar un entorno virtual. Ejecuta el siguiente comando para instalar las librerías necesarias:
pip install flask opencv-python tensorflow numpy
Paso 3: Iniciar el servidor
Ejecuta el archivo principal de la aplicación:
python app.py
(En algunos sistemas Windows puede requerir el comando py app.py o python3 app.py)
Paso 4: Abrir la aplicación
Abre tu navegador web y dirígete a la siguiente dirección:
http://127.0.0.1:5000/
Estructura de Archivos
/
&boxa;── app.py                       # Servidor Flask principal
&boxa;── modelo_adivina_dibujo.h5       # Modelo CNN pre-entrenado
&boxa;── README.md                    # Este archivo de documentación
&boxa;── templates/
    &boxa;── index.html               # Interfaz de usuario (HTML/JS/Tailwind)

