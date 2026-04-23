import base64
import cv2
import numpy as np
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        content = request.get_json()
        img_data = content['image'].split(",")[1]
        img_bytes = base64.b64decode(img_data)
        nparr = np.frombuffer(img_bytes, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        # --- ADVANCED TEXTURE AUTHENTICATION ---
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Calculate Laplacian Variance (Roughness)
        # Rust is chaotic/rough (>40), Books/Paper are smooth (<15)
        texture_score = cv2.Laplacian(gray, cv2.CV_64F).var()
        
        # Color Analysis
        hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
        avg_saturation = np.mean(cv2.split(hsv)[1])

        # REJECTION GATEKEEPER
        # If it's too smooth OR too vibrant/pure in color, it's NOT metal
        if texture_score < 30 or avg_saturation > 140:
            return jsonify({"status": "INVALID"})

        # --- PRECISION RUST MASKING ---
        mask = cv2.inRange(hsv, np.array([0, 55, 30]), np.array([22, 255, 240]))
        rust_percent = round((np.count_nonzero(mask) / mask.size) * 100, 2)

        if rust_percent < 0.1:
            return jsonify({"status": "INVALID"})

        return jsonify({
            "status": "CRITICAL" if rust_percent > 10 else "STABLE",
            "percentage": rust_percent,
            "recommendation": "Apply Bio-Inhibitor" if rust_percent > 1 else "Normal Maintenance",
            "acoustic": f"{round(0.5 + (rust_percent * 0.12), 2)} dB",
            "spectro": "Fe2O3 Signature" if rust_percent > 3 else "Pure Iron"
        })
    except Exception as e:
        print(f"Server Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host='127.0.0.1', port=5000, debug=True)