from transformers import pipeline

# Load pre-trained emotion detection model
emotion_model = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base"
)

def detect_emotion(text):
    """
    Detects emotion from text input
    """
    result = emotion_model(text)
    # Return the label with highest score
    return result[0]['label']
