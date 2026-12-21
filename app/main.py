
from fastapi import FastAPI

from app.modules.users.router import router as users_router
from app.modules.zones.router import router as zones_router
from app.modules.clients.router import router as clients_router
from app.modules.livreures.router import router as livreurs_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.colis.router import router as colis_router
from app.modules.historique.router import router as historique_router

app = FastAPI(
    title="Smart Delivery Management System",
    description="API de gestion intelligente des livraisons",
    version="1.0.0"
)

app.include_router(users_router, prefix="/api/v1")
app.include_router(zones_router, prefix="/api/v1")
app.include_router(clients_router, prefix="/api/v1")
app.include_router(livreurs_router, prefix="/api/v1")
app.include_router(destinataires_router, prefix="/api/v1")
app.include_router(colis_router, prefix="/api/v1")
app.include_router(historique_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"message": "Smart Delivery API is running"}
