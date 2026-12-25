"""Python Zero-to-Practice (తెలుగు) | 10 · Python లైబ్రరీలు | పాఠం 51: TensorFlow ఫ్రేమ్‌వర్క్

TensorFlow ఒక machine-learning framework. Neural networks తో సహా models ను తయారుచేసి train చేయడానికి దీన్ని వాడతారు. ఈ ఉదాహరణ ఎక్కువగా వాడే పది APIs చూపిస్తుంది, ఇది Google Colab లో run అవుతుంది.

Run చేయడానికి:  python 10_05_tensorflow.py

ఆశించిన output (Expected output):
    [[0. 0.]
     [0. 0.]]
    [1. 2. 3. 4.]
    [[ 7. 10.]
     [15. 22.]]
    2.5
    4.0
    Training finished
"""

import tensorflow as tf

a = tf.constant([[1.0, 2.0], [3.0, 4.0]])     # 1. constant(): మారని (fixed) tensor
w = tf.Variable(2.0)                          # 2. Variable(): మారగలిగే విలువ
print(tf.zeros([2, 2]).numpy())               # 3. zeros(): అన్నీ సున్నాలతో tensor
print(tf.reshape(a, [4]).numpy())             # 4. reshape(): shape ను మారుస్తుంది
print(tf.matmul(a, a).numpy())                # 5. matmul(): matrix గుణకారం
print(tf.reduce_mean(a).numpy())              # 6. reduce_mean(): సగటు (average)
with tf.GradientTape() as tape:               # 7. GradientTape(): gradients లెక్కించడానికి
    loss = w * w
print(tape.gradient(loss, w).numpy())
model = tf.keras.Sequential([                 # 8. Sequential(): layers ను ఒకదాని తర్వాత ఒకటి పేరుస్తుంది
    tf.keras.layers.Input(shape=(1,)),
    tf.keras.layers.Dense(1),                 # 9. Dense(): ఒక connected layer
])
model.compile(optimizer="adam", loss="mse")   # 10. compile(): model ఎలా నేర్చుకోవాలో set చేస్తుంది
model.fit(tf.constant([[1.0], [2.0]]), tf.constant([[2.0], [4.0]]), epochs=2, verbose=0)
print("Training finished")
