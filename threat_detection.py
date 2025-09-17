import os
import numpy as np
from ai_detection.anomaly_model import build_model
from utils.gps_utils import detect_gps_spoofing


class ThreatDetection:
    def __init__(self) -> None:
        """Initialize the anomaly detection model and load weights."""
        self.model = build_model()

        # Use absolute path relative to this script
        script_dir = os.path.abspath(os.path.dirname(__file__))
        model_path = os.path.join(script_dir, "anomaly_model.h5")

        if os.path.exists(model_path):
            self.model.load_weights(model_path)
        else:
            raise FileNotFoundError(f"⚠️ Model weights not found at: {model_path}")

    def analyze_telemetry(self, telemetry: list[float]) -> dict[str, float | bool]:
        """
        Analyze incoming telemetry for anomalies and GPS threats.

        Args:
            telemetry (list[float]): Telemetry in format [speed, altitude, lat, lon, ...].

        Returns:
            dict: {"anomaly_prob": float, "gps_threat": bool}
        """
        if len(telemetry) < 4:
            raise ValueError("Telemetry must include at least [speed, altitude, lat, lon].")

        X = np.array(telemetry, dtype=float).reshape(1, -1)
        anomaly_prob = float(self.model.predict(X, verbose=0)[0][0])
        gps_threat = detect_gps_spoofing(telemetry[2], telemetry[3])

        return {
            "anomaly_prob": anomaly_prob,
            "gps_threat": gps_threat,
        }


if __name__ == "__main__":
    # Quick test with sample telemetry
    try:
        detector = ThreatDetection()
        sample_telemetry = [120.0, 1500.0, 37.7749, -122.4194]  # [speed, alt, lat, lon]
        result = detector.analyze_telemetry(sample_telemetry)
        print("✅ Threat analysis result:", result)
    except FileNotFoundError as e:
        print(e)



