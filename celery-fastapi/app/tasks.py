from celery import Celery
import time

# Create Celery app
celery_app = Celery(
    "worker",
    # broker="redis://localhost:6379/0",  # Redis or RabbitMQ is required for this part
    broker="redis://redis:6379/0",
    # backend="db+mysql://user1:ecompassword@localhost/celery_db"  # MySQL as the result backend
    backend="db+mysql+pymysql://user1:ecompassword@mysql_source/celery_db"

)


@celery_app.task
def send_email_task(to: str):
    print(f"Sending email to {to}...")
    time.sleep(5)  # Simulate delay
    print(f"Email successfully sent to {to}")
    return f"Email sent to {to}"
