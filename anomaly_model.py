import tensorflow as tf
from tensorflow.keras import layers, models
import numpy as np
import os

def build_model(input_shape=(4,)):
    model = models.Sequential([
        layers.Input(shape=input_shape),
        layers.Dense(64, activation='relu'),
        layers.Dense(32, activation='relu'),
        layers.Dense(1, activation='sigmoid')
    ])
    model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
    return model

if __name__ == "__main__":
    model = build_model(input_shape=(4,))
    # Dummy data with 4 features
    X_dummy = np.random.rand(100, 4)
    y_dummy = np.random.randint(0, 2, 100)
    model.fit(X_dummy, y_dummy, epochs=5, verbose=0)

    # Save model in ai_detection folder
    path = os.path.join(os.path.dirname(__file__), "anomaly_model.h5")
    model.save(path)
    print(f"✅ Model weights saved at {path}")



