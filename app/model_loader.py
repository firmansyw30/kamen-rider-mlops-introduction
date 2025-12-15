import os
import tensorflow as tf
from google.cloud import storage
from app.config import MODEL_BUCKET, MODEL_BLOB_PATH, MODEL_LOCAL_PATH

_model = None

def load_model():
    global _model

    if _model is None:
        if not os.path.exists(MODEL_LOCAL_PATH):
            print("⬇️ Downloading model from GCS...")
            os.makedirs(os.path.dirname(MODEL_LOCAL_PATH), exist_ok=True)

            client = storage.Client()
            bucket = client.bucket(MODEL_BUCKET)
            blob = bucket.blob(MODEL_BLOB_PATH)
            blob.download_to_filename(MODEL_LOCAL_PATH)

        print("✅ Loading model...")
        _model = tf.keras.models.load_model(MODEL_LOCAL_PATH)

    return _model
