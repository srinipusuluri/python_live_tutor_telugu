"""Python Zero-to-Practice (తెలుగు) | అనుబంధం · భాగం 2 – ML algorithms (11–20) | పాఠం 139: 19. RNN తో text వర్గీకరణ (RNN Text Classifier)

Recurrent Neural Network (RNN) ఒక వాక్యాన్ని పదం పదంగా చదువుతూ, ముందు వచ్చిన పదాలను memory లో గుర్తుపెట్టుకుంటుంది. ఇక్కడ అది వాక్యాలకు positive లేదా negative అని label ఇస్తుంది. ఇది Google Colab లో run అవుతుంది.

Run చేయడానికి:  python A2_19_rnn_text_classifier.py

ఆశించిన output (Expected output):
    Training accuracy: 1.0
    'i love this story' -> positive
    'this movie is boring' -> negative
"""

# RNN FOR TEXT: Recurrent Neural Network పదాలను ఒక్కొక్కటిగా చదివి, సందర్భాన్ని (context) గుర్తుపెట్టుకుంటుంది
# data కోసం numpy, neural network కోసం TensorFlow
import numpy as np
import tensorflow as tf
from tensorflow.keras import layers

tf.keras.utils.set_random_seed(42)                  # ప్రతిసారీ అవే ఫలితాలు

# ఆరు positive వాక్యాలు, తర్వాత ఆరు negative వాక్యాలు
texts = ["i love this movie", "this film is great", "what a wonderful story",
         "i really enjoyed it", "amazing and fun", "the acting is good",
         "i hate this movie", "this film is awful", "what a terrible story",
         "i really disliked it", "boring and slow", "the acting is bad"]
labels = np.array([1] * 6 + [0] * 6)                # 1 = positive, 0 = negative

# Step 1: ప్రతి పదాన్ని ఒక సంఖ్యగా మార్చి, ప్రతి వాక్యాన్ని 6 పదాల పొడవుకు pad చేద్దాం
# పదాలు సంఖ్యలుగా మారతాయి; చిన్న వాక్యాలకు చివర సున్నాలు (zeros) కలుపుతారు
vectorize = layers.TextVectorization(output_sequence_length=6)
vectorize.adapt(texts)
# X లో ప్రతి వాక్యానికి ఒక row, 6 columns ఉంటాయి
X = vectorize(np.array(texts))

# Step 2: network ను తయారుచేద్దాం
model = tf.keras.Sequential([
    # ప్రతి input అనేది 6 పద-సంఖ్యలు ఉన్న ఒక వాక్యం
    layers.Input(shape=(6,)),
    layers.Embedding(input_dim=vectorize.vocabulary_size(), output_dim=16),  # పదం -> vector
    layers.SimpleRNN(16),                           # ఇదే memory: పదం పదంగా చదువుతుంది
    # ఒకే ఒక సంఖ్య: 1 కి దగ్గరైతే positive, 0 కి దగ్గరైతే negative
    layers.Dense(1, activation="sigmoid"),          # 0 నుంచి 1 మధ్య output
])
# network ఎలా నేర్చుకోవాలో, ఏమి కొలవాలో ఎంచుకుందాం
# Adam weights ను update చేస్తుంది; binary crossentropy error ను కొలుస్తుంది
model.compile(optimizer=tf.keras.optimizers.Adam(0.01),
              loss="binary_crossentropy", metrics=["accuracy"])

# Step 3: train చేద్దాం
# epochs=60 అంటే data ను 60 సార్లు చదువుతుంది
model.fit(X, labels, epochs=60, verbose=0)
print("Training accuracy:", round(model.evaluate(X, labels, verbose=0)[1], 2))

# Step 4: కొత్త వాక్యాలతో ప్రయత్నిద్దాం
# Predict: score 0.5 కంటే ఎక్కువైతే positive
sentence_1 = "i love this story"      # INPUT: మొదటి వాక్యం
sentence_2 = "this movie is boring"   # INPUT: రెండో వాక్యం
tests = [sentence_1, sentence_2]
# 0.5 కంటే ఎక్కువ ఉన్న scores ను positive గా లెక్కిస్తాం
for text, score in zip(tests, model.predict(vectorize(np.array(tests)), verbose=0)[:, 0]):
    print(f"'{text}' -> {'positive' if score > 0.5 else 'negative'}")
