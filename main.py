from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from sections.shared.app.db import ConnectionDB
from sections.shared.app.logger import logger
from sections.shared.app.middleware import cargar_midleware


class MainApp(FastAPI):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.db = None 
    
    def test_connection_db(self):
        self.db = ConnectionDB()
        self.db.test_connection()

    def cargar_routes(self):
        """
        Carga las rutas de la aplicación.
        """
        @self.get("/")
        async def root():
            return {"message": "Bienvenido a la API FastAPI con Middleware"}

        @self.get("/health")
        async def health_check():
            return {"status": "ok"}

        logger.info("Rutas cargadas correctamente")

if __name__ == "__main__":
    #crear aplicación FastAPI
    app = MainApp(title="FastAPI Example with Middleware", version="1.0.0")

    #cargar configuración

    cargar_midleware(app)
    app.cargar_routes()

    # Test de aplicación
    app.test_connection_db()  # Test de conexión a la base de datos


    import uvicorn
    logger.info("Aplicación FastAPI iniciada correctamente")

    uvicorn.run(app, host="0.0.0.0", port=8000)
