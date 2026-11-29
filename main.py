from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

import models
from database import engine
from routes import auth, mensajes, productos, usuarios

# Crea las tablas en dulcefran.db si todavía no existen (no borra datos
# existentes en próximos arranques).
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API DulceFran",
    description="API del backend de DulceFran - Parcial 3 DSY1104",
    version="1.0.0",
)

# --- CORS: permite que el frontend (Vite, puerto 5173) consuma esta API ---
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Rutas ---
# Todas las rutas quedan bajo /api/v1 (versionado de la API, buena práctica
# de API REST pedida en el Anexo 1 del parcial). Si en el futuro se necesita
# una v2 con cambios incompatibles, se puede agregar sin romper la v1.
PREFIJO_API = "/api/v1"
app.include_router(auth.router, prefix=PREFIJO_API)
app.include_router(productos.router, prefix=PREFIJO_API)
app.include_router(usuarios.router, prefix=PREFIJO_API)
app.include_router(mensajes.router, prefix=PREFIJO_API)


@app.get("/")
def raiz():
    return {
        "mensaje": "API DulceFran funcionando. Visita /docs para ver la documentación.",
        "version_api": "v1",
        "base": PREFIJO_API,
    }
