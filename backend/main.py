from fastapi import FastAPI
from routes.chat_routes import router as chat_router
from routes.image_routes import router as image_router

app = FastAPI(title="AI Chat + Image API")

app.include_router(chat_router)
app.include_router(image_router)


@app.get("/")
def root():
    return {"status": "Running 🚀"}
