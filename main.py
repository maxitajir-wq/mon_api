from fastapi import FastAPI, File, UploadFile
import shutil
import os

app = FastAPI()

# Créer dossier uploads si n'existe pas
if not os.path.exists("uploads"):
    os.makedirs("uploads")

@app.get("/")
def home():
    return {"message": "API is running"}

@app.post("/upload")
async def upload_image(image: UploadFile = File(...)):
    with open(f"uploads/{image.filename}", "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)
    return {"message": "Image uploaded", "file": image.filename}
