from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io
from contextlib import asynccontextmanager

from app.model_loader import load_model
from app.inference import preprocess_image, predict


model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    print("🚀 Starting up application...")
    model = load_model()
    print("✅ Model loaded successfully")
    yield
    print("🛑 Shutting down application...")


app = FastAPI(
    title="Kamen Rider ML Inference API",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health():
    return {
        "status": "ok",
        "model_loaded": model is not None
    }


@app.post("/predict")
async def predict_image(file: UploadFile = File(...)):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")

    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(status_code=400, detail="Invalid image type")

    image_bytes = await file.read()
    image = Image.open(io.BytesIO(image_bytes))

    processed = preprocess_image(image)
    predictions = predict(model, processed)

    if not predictions:
        return {
            "result": "Unknown / Low confidence",
            "confidence": None,
            "predictions": []
        }

    best = predictions[0]

    return {
        "result": best["class"],
        "confidence": best["confidence"],
        "predictions": predictions
    }
