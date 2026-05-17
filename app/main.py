from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import pdf

app = FastAPI(title="PDFKit API", version="1.0.0")

# CORS — allow your Netlify frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",        # local dev
        "https://*.netlify.app",        # netlify preview
        "https://pdfkit-app.netlify.app",   # replace with your actual netlify URL
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(pdf.router, prefix="/api")

@app.get("/")
def root():
    return {"status": "PDFKit API is running"}