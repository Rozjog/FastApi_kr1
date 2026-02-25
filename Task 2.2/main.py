from fastapi import FastAPI, HTTPException
from models import Feedback

app = FastAPI()
forbidden_words = ["кринж", "рофл", "вайб"]
feedbacks = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):  
    message_lower = feedback.message.lower()
    for word in forbidden_words:
        if word in message_lower: 
            raise ValueError("Использование недопустимых слов")
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }   