from fastapi import FastAPI
from models import FeedBack

feedbacks = []
app = FastAPI()

@app.post("/feedback")
async def create_feedback(feedback: FeedBack):  
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }       