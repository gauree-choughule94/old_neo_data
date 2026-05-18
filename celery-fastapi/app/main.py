from fastapi import FastAPI
from app.tasks import send_email_task

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to FastAPI with Celery"}

@app.post("/send-email/")
def send_email(to: str):
    # Send async task
    send_email_task.delay(to)
    return {"message": f"Email will be sent to {to}"}
