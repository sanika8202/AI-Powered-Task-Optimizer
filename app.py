from fastapi import FastAPI
from emotion import detect_emotion
from recommend import recommend_task
from database import save_emotion

app = FastAPI(title="Amdox AI Task Optimizer")

@app.get("/")
def home():
    return {"message": "Welcome to Amdox AI Task Optimizer"}

@app.post("/analyze")
def analyze(text: str):
    # Step 1: Detect Emotion
    emotion = detect_emotion(text)
    
    # Step 2: Recommend Task
    task = recommend_task(emotion)
    
    # Step 3: Save to Database
    save_emotion(emotion, task)
    
    # Step 4: Return Response
    return {
        "text": text,
        "detected_emotion": emotion,
        "recommended_task": task
    }
