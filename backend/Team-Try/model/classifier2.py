import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing import image
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# -------------------------
# Load trained model
# -------------------------
model = tf.keras.models.load_model("road_quality_classifier.h5")

# Backbone + pooling
backbone = model.layers[0]
gap_layer = model.layers[1]

# -------------------------
# Image preprocessing
# -------------------------
def process_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)
    return img_array


# -------------------------
# ✅ NEW NAME FUNCTION
# -------------------------
def validate_and_extract_features(img_path, threshold=0.5):
    try:
        img_array = process_image(img_path)

        probability = model.predict(img_array)[0][0]

        if probability >= threshold:
            # ❌ Not clear road
            features = backbone(img_array, training=False)
            embedding = gap_layer(features).numpy()[0]

            embedding = embedding / np.linalg.norm(embedding)

            return {
                "label": "Not Clear Road",
                "is_clear": False,
                "confidence": float(probability),
                "embedding": embedding
            }

        else:
            # ✅ Clear road
            return {
                "label": "Clear Road",
                "is_clear": True,
                "confidence": float(1 - probability),
                "embedding": None
            }

    except Exception as e:
        return {"error": str(e)}