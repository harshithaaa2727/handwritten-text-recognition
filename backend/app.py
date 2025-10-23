from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import numpy as np
import cv2
import joblib

from recognition.preprocess import preprocess_image
from recognition.segment import segment_characters
from recognition.classifier import recognize_text

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*']
)

# Load trained model on startup
model = joblib.load('models/knn_model.pkl')

@app.post("/recognize")
async def recognize(file: UploadFile = File(...)):
    contents = await file.read()
    np_arr = np.frombuffer(contents, np.uint8)
    cv_image = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    if cv_image is None:
        print("ERROR: Could not read image. Check the upload format.")
        return {"recognized_text": "Could not read image."}

    print("[Debug] Image uploaded:", cv_image.shape)
    processed = preprocess_image(cv_image)
    if processed is None:
        print("ERROR: Preprocessing failed.")
        return {"recognized_text": "Preprocessing failed."}
    print("[Debug] After preprocessing:", processed.shape)

    rois = segment_characters(processed)
    print(f"[Debug] ROIs detected: {len(rois)}")

    if not rois:
        print("WARNING: No character segments detected.")
        return {"recognized_text": ""}

    text = recognize_text(rois, model)
    print("[Debug] Recognized text:", text)
    return {"recognized_text": text}

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app, host='0.0.0.0', port=8000)
