# NanoGuard: Multi-Modal Corrosion Detection System 🛠️

**NanoGuard** is an advanced Non-Destructive Testing (NDT) tool designed for real-time identification and analysis of metallic oxidation (rust). Unlike basic color-based detectors, NanoGuard uses **Texture Topography** and **Spectral Fusion** to ensure high-precision results.

## 🌟 Why NanoGuard is Different
Most student projects fail because they identify any "orange" object as rust. NanoGuard solves this by using:
- **Surface Chaos Analysis:** Measures Laplacian Variance to distinguish between smooth synthetic materials (books, plastic) and pitted, rough corrosion.
- **Histogram Normalization (CLAHE):** Stabilizes image data to work in varied lighting conditions (Dark labs vs. Bright sunlight).
- **Multi-Modal Feedback:** Integrated audio cues and simulated acoustic emission data for a full industrial experience.

## 🚀 Technical Methodology
The core "Brain" of the system follows a three-step validation process:
1. **Denoising:** Gaussian filtration removes camera sensor grain.
2. **Texture Guard:** Sobel derivatives calculate the "Roughness" of the surface.
3. **Spectral Fusion:** Targeted HSV masking identifies the Ferric Oxide ($Fe_{2}O_{3}$) signature.

## 🛠️ Tech Stack
- **Languages:** Python 3.x, JavaScript, HTML5, CSS3
- **Libraries:** OpenCV, NumPy, Flask, Flask-CORS
- **Audio:** Web Audio API (Live Frequency Synthesis)

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YourUsername/NanoGuard.git](https://github.com/YourUsername/NanoGuard.git)
   cd NanoGuard