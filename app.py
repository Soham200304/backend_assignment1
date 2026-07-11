from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message" : "Backend is running!"
    }

@app.get("/about")
def about_us():
    return {
        "name" : "Soham Naik",
        "learning" : "Backend"
    }