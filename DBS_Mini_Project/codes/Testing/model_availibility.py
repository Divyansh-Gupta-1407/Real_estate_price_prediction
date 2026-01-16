import tensorflow as tf

file_path = r"C:\Users\Akshat - Personal\Visual Studio Code\DBS_Mini_Project\model.keras"

model = tf.keras.models.load_model(file_path)
model.summary()