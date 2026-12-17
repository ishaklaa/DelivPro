from fastapi import FastAPI

from app.core.config import settings
from app.core.exceptions import SDMSException
from app.core.exception_handlers import (
    sdms_exception_handler,
    validation_exception_handler,
    unexpected_exception_handler
)
from fastapi.exceptions import RequestValidationError

from app.modules.zones.router import router as zones_router


app = FastAPI(title=settings.APP_NAME)

# Gestion centralisée des erreurs
app.add_exception_handler(
    SDMSException,
    sdms_exception_handler
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    Exception,
    unexpected_exception_handler
)

# Enregistrement des routes
app.include_router(zones_router)


@app.get("/")
def home():
    return {"message": "Welcome to DelivPro API"}