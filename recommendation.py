def recommend_task(emotion):
    """
    Suggest tasks based on detected emotion
    """
    if emotion in ["joy", "love"]:
        return "Creative / Brainstorming tasks"
    elif emotion in ["sadness", "fear"]:
        return "Light routine / supportive tasks"
    elif emotion in ["anger", "disgust"]:
        return "Short break + simple tasks"
    else:
        return "Normal tasks"
