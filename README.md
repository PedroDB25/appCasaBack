# 🛒 Inventario y Lista de Compras - Backend (FastAPI + SQLite)

Este proyecto es un backend API simple construido con **FastAPI** y **SQLite** para gestionar listas de la compra y un inventario de productos.

## 🚀 Características

- Crear listas de compras con productos, cantidades y precios.
- Inventario actualizado automáticamente con cada compra.
- Estado de productos: `nuevo`, `abierto`, `agotado`.

---

## 📦 Requisitos

- Python 3.10 o superior
- `pip` (instalador de paquetes de Python)
- (opcional) `virtualenv` para entorno virtual

---

## 🛠 Instalación

### 1. Clonar el repositorio

```
git clone https://github.com/tu_usuario/tu_repositorio.git
cd tu_repositorio
```

### 2. Crear entorno virtual (opcional pero recomendado)
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate


### 3. Instalar dependencias

```
pip install -r requirements.txt
### 4.  Crear la base de datos SQLite
```
Ejecuta el script de creación de tablas:

```
sqlite3 database.sqlite3 < schema.sql
Asegúrate de tener sqlite3 instalado. En la mayoría de sistemas viene por defecto.
```

### 5. ▶️ Ejecución del servidor
Lanza el servidor con:

```
uvicorn app.main:app --reload
```
El backend estará disponible en:

```
http://localhost:8000
```
Puedes acceder a la documentación interactiva en:

```
Swagger UI: http://localhost:8000/docs

Redoc: http://localhost:8000/redoc
```

### 6. 📬 Probar un endpoint
Crear una compra
POST /compras/

JSON de ejemplo:
```
{
  "fecha": "2025-08-03",
  "tienda": "Supermercado X",
  "productos": [
    {
      "nombre": "Leche",
      "cantidad": 2,
      "precio_unitario": 1.25
    },
    {
      "nombre": "Pan",
      "cantidad": 1,
      "precio_unitario": 0.9
    }
  ]
}
```
### 7. 🧱 Estructura del proyecto
```
app/
├── main.py         # Punto de entrada FastAPI
├── db.py           # Conexión SQLite
├── models.py       # Esquemas Pydantic
├── crud.py         # Operaciones de base de datos
├── schema.sql      # Script SQL para inicializar la base de datos
requirements.txt     # Dependencias
README.md            # Esta guía
```
### 8. 📌 Próximos pasos
Endpoints para consultar y actualizar el inventario.

Filtros por estado de producto (abierto, agotado, etc.).

Autenticación de usuario (opcional a futuro).

### 6. 📝 Licencia
MIT © Tu Nombre o Usuario

---

¿Quieres que te genere también un logo textual o gráfico para usar en la cabecera del `README`?  
¿O añadimos alguna sección para despliegue en la nube o dockerizado más adelante?