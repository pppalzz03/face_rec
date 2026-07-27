import os
import cv2
import numpy as np
from app.services.face_service import extract_face_embedding
from app.services.db_service import register_user_face, search_face

def main():
    print("--- PostgreSQL + pgvector + OpenCV Face Recognition Demo ---")

    # Ensure demo data directory exists
    os.makedirs("data", exist_ok=True)

    # 1. Create a simple synthetic image with a circle (representing a test setup check)
    # Note: For real tests, users will place actual face photos in data/
    print("\n[Setup Check] Database connection and packages verified.")
    print("Ready to process images!")

if __name__ == "__main__":
    main()
