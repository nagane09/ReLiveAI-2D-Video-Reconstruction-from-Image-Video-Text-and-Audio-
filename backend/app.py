from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

# AI Pipeline Imports
from aipipeline.analyze_text import analyze_text
from aipipeline.analyze_audio import analyze_audio
from aipipeline.analyze_image import analyze_image
from aipipeline.merge_json import merge_json

app = FastAPI()

# ---------------------------------
# Enable CORS
# ---------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------
# Create Required Folders
# ---------------------------------

os.makedirs("backend/uploads", exist_ok=True)
os.makedirs("backend/outputs", exist_ok=True)

# ---------------------------------
# Home Route
# ---------------------------------

@app.get("/")
def home():
    return {
        "message": "Backend Working"
    }

# ---------------------------------
# Generate Merged JSON
# ---------------------------------

@app.post("/generate-json")
async def generate_json(

    text: UploadFile = File(...),
    audio: UploadFile = File(...),
    image: UploadFile = File(...)

):

    try:

        # ---------------------------------
        # Check Uploaded Files
        # ---------------------------------

        if not text.filename:
            return {"error": "Please upload a text file"}

        if not audio.filename:
            return {"error": "Please upload an audio file"}

        if not image.filename:
            return {"error": "Please upload an image"}

        # ---------------------------------
        # Save Uploaded Files
        # ---------------------------------

        with open("backend/uploads/input_text.txt", "wb") as buffer:
            shutil.copyfileobj(text.file, buffer)

        with open("backend/uploads/input_audio.mp3", "wb") as buffer:
            shutil.copyfileobj(audio.file, buffer)

        with open("backend/uploads/input_image.jpg", "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        print("✅ Files Uploaded Successfully")

        # ---------------------------------
        # Analyze Text
        # ---------------------------------

        analyze_text(
            "backend/uploads/input_text.txt",
            "backend/outputs/event_output.json"
        )

        print("✅ Text Analysis Completed")

        # ---------------------------------
        # Analyze Audio
        # ---------------------------------

        analyze_audio(
            "backend/uploads/input_audio.mp3",
            "backend/outputs/audio_output.json"
        )

        print("✅ Audio Analysis Completed")

        # ---------------------------------
        # Analyze Image
        # ---------------------------------

        analyze_image(
            "backend/uploads/input_image.jpg",
            "backend/outputs/image_output.json"
        )

        print("✅ Image Analysis Completed")

        # ---------------------------------
        # Merge JSON Files
        # ---------------------------------

        merge_json(
            [
                "backend/outputs/audio_output.json",
                "backend/outputs/event_output.json",
                "backend/outputs/image_output.json"
            ],
            "backend/outputs/merged_events.json"
        )

        print("✅ merged_events.json Created Successfully")

        # ---------------------------------
        # Return JSON File
        # ---------------------------------

        return FileResponse(
            path="backend/outputs/merged_events.json",
            media_type="application/json",
            filename="merged_events.json"
        )

    except Exception as e:

        print("❌ ERROR:", e)

        return {
            "success": False,
            "message": str(e)
        }