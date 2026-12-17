import logging

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError

from app.core.exceptions import SDMSException

logger = logging.getLogger("DelivPro")


async def sdms_exception_handler(
    request: Request,
    exc: SDMSException
):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "message": exc.message,
                "status_code": exc.status_code
            }
        }
    )


async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "message": "Données invalides",
                "status_code": 422
            }
        }
    )


async def unexpected_exception_handler(
    request: Request,
    exc: Exception
):
    logger.exception("Erreur inattendue")

    return JSONResponse(
        status_code=500,
        content={
            "error": {
                "message": "Une erreur interne est survenue",
                "status_code": 500
            }
        }
    )