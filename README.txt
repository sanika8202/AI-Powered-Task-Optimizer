Features
-Emotion detection from text using Machine Learning
-Mood-based task recommendation
-Mood history storage using database
-REST API using FastAPI
-Easy to extend with face and voice emotion detection
-Suitable for employee productivity and HR analytics

Tech Stack
-Language: Python
-Backend: FastAPI
-Machine Learning: NLP (Transformers)
-Database: SQLite
-Libraries: torch, transformers, uvicorn


Project Structure
project/
 ├── app.py
 ├── emotion.py
 ├── recommend.py
 ├── database.py
 └── requirements.txt

Installation
pip install fastapi uvicorn torch transformers

How to Run
uvicorn app:app --reload


Open browser
http://127.0.0.1:8000/docs


Example Input
I feel stressed and tired today

Output
Detected Emotion: sadness  
Recommended Task: Light routine / supportive tasks





