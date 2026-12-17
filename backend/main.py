
from urllib.parse import quote

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, EmailStr, Field


app = FastAPI(
    title="Premi Sri Portfolio API",
    description="Portfolio backend using Python FastAPI without a database.",
    version="1.0.0"
)


# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "null"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"]
)


# Contact form data structure
class ContactRequest(BaseModel):

    name: str = Field(min_length=2, max_length=80)

    email: EmailStr

    subject: str = Field(min_length=3, max_length=120)

    message: str = Field(min_length=10, max_length=2000)


# Home API
@app.get("/")
def home():

    return {
        "message": "Premi Sri Portfolio API is running!",
        "documentation": "/docs"
    }


# Backend health check
@app.get("/api/health")
def health_check():

    return {
        "status": "success",
        "message": "FastAPI backend connected successfully!"
    }


# Portfolio profile API
@app.get("/api/profile")
def get_profile():

    return {
        "name": "Premi Sri Luxmi G",
        "role": "MCA Student and Developer",
        "email": "premisriluxmi@gmail.com",
        "location": "Tiruchirappalli, Tamil Nadu",
        "skills": [
            "HTML",
            "CSS",
            "JavaScript",
            "Python",
            "FastAPI",
            "SQL"
        ]
    }


# Contact API
@app.post("/api/contact")
def contact(data: ContactRequest):

    body = (
        f"Name: {data.name}\n"
        f"Email: {data.email}\n\n"
        f"{data.message}"
    )

    mailto = (
        "mailto:premisriluxmi@gmail.com"
        f"?subject={quote(data.subject)}"
        f"&body={quote(body)}"
    )

    return {
        "status": "success",
        "message": "Email draft is ready.",
        "mailto": mailto,
        "stored": False
    }


# Open email application
@app.get("/api/contact/open")
def open_contact():

    return RedirectResponse(
        "mailto:premisriluxmi@gmail.com"
    )
