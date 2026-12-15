from fastapi import FastAPI

app = FastAPI(
    title="Smart Delivery Management System",
    description="API de gestion logistique SmartLogi",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Bienvenue dans SDMS",
        "status": "running"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}