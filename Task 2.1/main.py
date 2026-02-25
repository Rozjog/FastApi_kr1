from fastapi import FastAPI
from models import FeedBack

app = FastAPI()
feedbacks = []

@app.post("/feedback")
async def create_feedback(feedback: FeedBack):
    feedbacks.append(feedback)
    return {
        "message": f"Спасибо за ваш отзыв!,{feedback.name} "
    }