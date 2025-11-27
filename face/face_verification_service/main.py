
import face_recognition
from fastapi import FastAPI, File, UploadFile
from pydantic import BaseModel
import numpy as np
import cv2
from typing import List
app = FastAPI()
class VerificationResult(BaseModel):
    verified: bool
    similarity_score: float
    bounding_box_1: List[int]
    bounding_box_2: List[int]
@app.post("/verify", response_model=VerificationResult)
async def verify_faces(image1: UploadFile = File(...), image2: UploadFile = File(...)):
    image1_data = await image1.read()
    image2_data = await image2.read()
    image1_np = np.frombuffer(image1_data, np.uint8)
    image2_np = np.frombuffer(image2_data, np.uint8)
    img1 = cv2.imdecode(image1_np, cv2.IMREAD_COLOR)
    img2 = cv2.imdecode(image2_np, cv2.IMREAD_COLOR)
    face_locations1 = face_recognition.face_locations(img1)
    face_encodings1 = face_recognition.face_encodings(img1, face_locations1)
    face_locations2 = face_recognition.face_locations(img2)
    face_encodings2 = face_recognition.face_encodings(img2, face_locations2)
    if not face_encodings1 or not face_encodings2:
        return {"verified": False, "similarity_score": 0.0, "bounding_box_1": [], "bounding_box_2": []}
    matches = face_recognition.compare_faces(face_encodings1, face_encodings2[0])
    face_distance = face_recognition.face_distance(face_encodings1, face_encodings2[0])
    similarity_score = 1 - face_distance[0]
    verified = matches[0]
    top1, right1, bottom1, left1 = face_locations1[0]
    bounding_box_1 = [top1, right1, bottom1, left1]
    top2, right2, bottom2, left2 = face_locations2[0]
    bounding_box_2 = [top2, right2, bottom2, left2]
    return {
        "verified": verified,
        "similarity_score": similarity_score,
        "bounding_box_1": bounding_box_1,
        "bounding_box_2": bounding_box_2,
    }
