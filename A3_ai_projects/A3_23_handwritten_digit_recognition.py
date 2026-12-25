"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – AI ప్రాజెక్టులు (21–30) | పాఠం 143: 23. చేతిరాత అంకెల గుర్తింపు (Digit Recognition)

MNIST dataset మీద train చేసిన ఒక చిన్న neural network తో, చేతితో రాసిన 0 నుంచి 9 వరకు ఉన్న అంకెలను గుర్తిస్తుంది.

Run చేయడానికి:  python A3_23_handwritten_digit_recognition.py

ఆశించిన output (Expected output):
    Example output:
    Epoch 3/3 ... accuracy: 0.9689
    Test accuracy: 97.45%
    Recognized digit: 7 | actual: 7
"""

# pip install tensorflow numpy
# numpy arrays ను చూసుకుంటుంది, TensorFlow neural networks ను తయారుచేస్తుంది
import numpy as np
import tensorflow as tf

# MNIST లో చేతితో రాసిన అంకెల 70,000 చిన్న బొమ్మలు ఉన్నాయి
(x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0       # pixels ను 0-1 మధ్యకు scale చేస్తుంది

# layers: బొమ్మను flatten చేయడం, patterns నేర్చుకోవడం, ఒక అంకెను ఎంచుకోవడం
model = tf.keras.Sequential([
    tf.keras.layers.Input(shape=(28, 28)),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(128, activation="relu"),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation="softmax"),     # ప్రతి అంకెకు ఒక output
])
# model ఎలా నేర్చుకోవాలో, ఏమి కొలవాలో ఎంచుకుందాం
model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
# Train: epochs=3 అంటే data మొత్తం మీద మూడు సార్లు వెళ్తుంది
model.fit(x_train, y_train, epochs=3, verbose=2)

# ఎప్పుడూ చూడని బొమ్మల మీద check చేద్దాం
loss, accuracy = model.evaluate(x_test, y_test, verbose=0)
print(f"Test accuracy: {accuracy:.2%}")

# ఒక బొమ్మను గుర్తించి, సరైన సమాధానంతో పోల్చుదాం
prediction = model.predict(x_test[:1], verbose=0)
print("Recognized digit:", int(np.argmax(prediction[0])), "| actual:", int(y_test[0]))
