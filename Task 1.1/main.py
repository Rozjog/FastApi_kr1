from fastapi import FastAPI
main = FastAPI()
@main.get("/")
async def root():
    return {"message": "Авторелоад действительно работает"}