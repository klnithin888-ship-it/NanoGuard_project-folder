import cv2
import numpy as np
import librosa

# 1. THE EYES: Spectral Color Analysis
def analyze_surface(image_path):
    img = cv2.imread(image_path)
    # Convert to HSV to isolate the 'rust' spectrum
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Rust color range (Oranges/Browns)
    lower_rust = np.array([0, 40, 40])
    upper_rust = np.array([25, 255, 255])
    
    mask = cv2.inRange(hsv, lower_rust, upper_rust)
    rust_percent = (np.sum(mask > 0) / mask.size) * 100
    return round(rust_percent, 2)

# 2. THE EARS: Acoustic Frequency Analysis
def analyze_structure(audio_path):
    y, sr = librosa.load(audio_path)
    # Get the center frequency of the sound
    centroid = librosa.feature.spectral_centroid(y=y, sr=sr)
    avg_freq = np.mean(centroid)
    
    # Logic: Healthy metal rings high, corroded metal thuds low
    status = "Solid/Healthy" if avg_freq > 1600 else "Internal Decay Detected"
    return status, round(avg_freq, 2)