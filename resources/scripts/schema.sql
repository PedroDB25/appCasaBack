-- Tabla de compras (cada registro es una lista de productos comprados)
CREATE TABLE compras (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT NOT NULL, -- ISO format: 'YYYY-MM-DD'
    tienda TEXT -- opciona
    precio_total DECIMAL(10, 2);
);

-- Productos incluidos en cada compra
CREATE TABLE productos_compra (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    compra_id INTEGER NOT NULL,
    nombre TEXT NOT NULL,
    cantidad INTEGER NOT NULL,
    precio_unitario REAL NOT NULL,
    FOREIGN KEY (compra_id) REFERENCES compras(id)
);

-- Inventario actual de productos
CREATE TABLE inventario (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE,
    cantidad INTEGER NOT NULL,
    estado TEXT CHECK(estado IN ('nuevo', 'abierto', 'agotado')) NOT NULL,
    ultima_actualizacion TEXT NOT NULL
);
