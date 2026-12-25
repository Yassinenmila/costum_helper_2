
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.modules.users.router import router as users_router
from app.modules.zones.router import router as zones_router
from app.modules.clients.router import router as clients_router
from app.modules.livreures.router import router as livreurs_router
from app.modules.destinataires.router import router as destinataires_router
from app.modules.colis.router import router as colis_router
from app.modules.historique.router import router as historique_router
from app.modules.auth.router import router as auth_router
from app.core.exceptions import AppException
from app.core.exception_handlers import (
    app_exception_handler,
    validation_exception_handler,
    http_exception_handler,
    global_exception_handler
)

from app.core.logger_config import setup_logging


# 1. Configuration des logs
setup_logging()


# 2. Création de l'application FastAPI
app = FastAPI(
    title="Smart Delivery Management System API",
    description="""
    API de gestion intelligente des livraisons.

    Cette API permet de gérer :
    - Les utilisateurs
    - Les clients
    - Les livreurs
    - Les zones de livraison
    - Les destinataires
    - Les colis
    - L'historique des livraisons
    """,
    version="1.0.0",
    docs_url="/swagger",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)


app.add_exception_handler(
    AppException,
    app_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    StarletteHTTPException,
    http_exception_handler
)

app.add_exception_handler(
    Exception,
    global_exception_handler
)


app.include_router(users_router, prefix="/api/v1")
app.include_router(zones_router, prefix="/api/v1")
app.include_router(clients_router, prefix="/api/v1")
app.include_router(livreurs_router, prefix="/api/v1")
app.include_router(destinataires_router, prefix="/api/v1")
app.include_router(colis_router, prefix="/api/v1")
app.include_router(historique_router, prefix="/api/v1")
app.include_router(auth_router, prefix="/api/v1")


@app.get("/", tags=["Accueil"])
async def root():
    return {
        "message": "Smart Delivery Management System API tatatatatatatattaattaatta",
        "documentation": "/swagger"
    }
