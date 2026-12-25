"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 140: 20. CNN: త్రిభుజాలు vs చతురస్రాలు

Convolutional Neural Network (CNN) అంచులు (edges), మూలలు (corners) లాంటి బొమ్మల patterns ను నేర్చుకుంటుంది. ఈ program తనే త్రిభుజాలు (triangles), చతురస్రాలు (squares) బొమ్మలు గీసి, తర్వాత వాటిని వేరువేరుగా గుర్తించడం నేర్చుకుంటుంది. ఇది Google Colab లో run అవుతుంది.

Run చేయడానికి:  python A2_20_cnn_triangles_vs_squares.py

ఆశించిన output (Expected output):
    Test accuracy: 1.0
    Predicted: ['triangle', 'triangle', 'square', 'square', 'triangle']
    Actual:    ['triangle', 'triangle', 'square', 'square', 'triangle']
"""

# CNN FOR IMAGES: triangles ను squares నుంచి వేరుచేసి గుర్తిస్తుంది. బొమ్మలను మనమే గీస్తాం, కాబట్టి downloads అవసరం లేదు.
# numpy బొమ్మలను తయారుచేస్తుంది, TensorFlow వాటి నుంచి నేర్చుకుంటుంది
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers

# fixed seeds వల్ల ప్రతిసారీ అవే ఫలితాలు వస్తాయి
tf.keras.utils.set_random_seed(42)
rng = np.random.default_rng(42)

def make_shape(label):
    """Draw one 28x28 black image with a white square (0) or triangle (1)."""
    # ఒక నల్లని బొమ్మతో మొదలుపెడదాం
    img = np.zeros((28, 28), dtype="float32")
    size = int(rng.integers(10, 20))                # random సైజు
    top = int(rng.integers(0, 28 - size))           # random స్థానం
    left = int(rng.integers(0, 28 - size))
    # ఆకారాన్ని ఒక్కో row చొప్పున రంగు వేద్దాం
    for row in range(size):
        if label == 0:                              # square: ప్రతి row పూర్తి వెడల్పుతో ఉంటుంది
            img[top + row, left:left + size] = 1.0
        else:                                       # triangle: కిందకు వెళ్ళే కొద్దీ rows వెడల్పు అవుతాయి
            half = (row + 1) // 2
            middle = left + size // 2
            img[top + row, max(middle - half, 0):middle + half + 1] = 1.0
    return img

# చాలా బొమ్మలను, వాటి సరైన సమాధానాలతో కలిపి తయారుచేద్దాం
def make_data(count):
    y = rng.integers(0, 2, count)                   # random labels
    X = np.array([make_shape(label) for label in y])
    return X[..., None], y                          # colour channel ను కలుపుతుంది

# నేర్చుకోవడానికి 2000 బొమ్మలు, test చేయడానికి 400
# నేర్చుకోవడానికి, test చేయడానికి వేర్వేరు బొమ్మలు
X_train, y_train = make_data(2000)
X_test, y_test = make_data(400)

# network ను layer తర్వాత layer గా తయారుచేద్దాం
# వీటిని మార్చి, తర్వాత మళ్ళీ run చేయండి
passes = 5       # INPUT: Training ఎన్నిసార్లు (epochs)
show_count = 5   # INPUT: ఎన్ని test బొమ్మలు check చేయాలి

model = tf.keras.Sequential([
    layers.Input(shape=(28, 28, 1)),
    layers.Conv2D(16, 3, activation="relu"),        # అంచులు (edges), మూలలు (corners) కనుగొంటుంది
    layers.MaxPooling2D(),                          # బొమ్మను చిన్నది చేస్తుంది, ముఖ్యమైన features ను ఉంచుతుంది
    layers.Conv2D(32, 3, activation="relu"),        # అంచులను కలిపి ఆకారాలుగా చేస్తుంది
    layers.MaxPooling2D(),
    # feature maps ను ఒక పొడవైన list గా మారుస్తుంది
    layers.Flatten(),
    # చివరి నిర్ణయానికి ముందు features ను కలుపుతుంది
    layers.Dense(32, activation="relu"),
    layers.Dense(1, activation="sigmoid"),          # 0 కి దగ్గర = square, 1 కి దగ్గర = triangle
])
# learning ను set చేసి, తర్వాత 5 passes train చేద్దాం
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
# batch_size=32 అంటే ప్రతి 32 బొమ్మల తర్వాత weights update అవుతాయి
model.fit(X_train, y_train, epochs=passes, batch_size=32, verbose=2)

# ఇంతకుముందు చూడని బొమ్మల మీద ఫలితాలు check చేద్దాం
print("Test accuracy:", round(model.evaluate(X_test, y_test, verbose=0)[1], 3))
names = ["square", "triangle"]
# మొదటి ఐదు అంచనాలను నిజమైన సమాధానాలతో పోల్చుదాం
predictions = model.predict(X_test[:show_count], verbose=0)[:, 0]
print("Predicted:", [names[int(p > 0.5)] for p in predictions])
print("Actual:   ", [names[label] for label in y_test[:show_count]])
