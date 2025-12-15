import numpy as np
import tensorflow as tf
from PIL import Image
from app.config import CLASS_NAMES

IMG_SIZE = 224

def preprocess_image(image: Image.Image):
    image = image.convert("RGB")
    image = image.resize((IMG_SIZE, IMG_SIZE))
    image = np.array(image)

    image = tf.keras.applications.efficientnet.preprocess_input(image)
    image = np.expand_dims(image, axis=0)

    return image

def predict(model, image, top_k=3, min_display_conf=0.5):
    preds = model.predict(image)[0]
    top_indices = preds.argsort()[-top_k:][::-1]

    results = []
    for i in top_indices:
        if preds[i] >= min_display_conf:
            results.append({
                "class": CLASS_NAMES[i],
                "confidence": float(preds[i])
            })

    return results
