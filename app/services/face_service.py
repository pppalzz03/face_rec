import cv2
import face_recognition
import numpy as np

def extract_face_embedding(image_path_or_array):
    """
    Reads an image (path or cv2 numpy array) and extracts a 128-dim face vector using OpenCV & face_recognition.
    """
    if isinstance(image_path_or_array, str):
        img_bgr = cv2.imread(image_path_or_array)
        if img_bgr is None:
            raise ValueError(f"Cannot read image from path: {image_path_or_array}")
    else:
        img_bgr = image_path_or_array

    # OpenCV reads as BGR -> Convert to RGB for face_recognition
    img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

    # Detect face locations
    locations = face_recognition.face_locations(img_rgb)
    if not locations:
        return None, "No face detected in the image"

    # Extract embeddings (returns a list of 128-float arrays)
    encodings = face_recognition.face_encodings(img_rgb, locations)
    
    return encodings[0], None
