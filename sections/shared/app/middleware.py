

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sections.shared.app.logger import logger


def cargar_midleware(cls):
    """
    Carga los middleware necesarios para la aplicación.
    """
    @cls.middleware("http")
    async def validation_middleware(request: Request, call_next):
        # Ejemplo de validación: requiere la cabecera 'X-Valid-User'
        user_header = request.headers.get("X-Valid-User")
        client = request.client.host if request.client else "unknown"
        logger.info("Petición: %s %s desde %s", request.method, request.url.path, client)
        
        if not user_header:
            logger.warning("Cabecera X-Valid-User faltante o vacía")
            return JSONResponse(
                status_code=400,
                content={"detail": "Missing or empty X-Valid-User header"}
            )
        
        # Loguea el usuario que hizo la petición
        logger.info("Usuario autenticado: %s", user_header)
        response = await call_next(request)
        return response
    logger.info("Middleware cargado correctamente")