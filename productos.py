from validaciones import validar_texto, validar_precio

# =========================
# CATEGORÍAS DISPONIBLES
# =========================
CATEGORIAS = {
    1: "Redes",
    2: "Computación",
    3: "Audio",
    4: "Oficina",
    5: "Pantallas",
    6: "Accesorios",
    7: "Almacenamiento",
    8: "Periféricos"
}

def registrar_producto(productos, contadores):
    print("\n📦 REGISTRAR NUEVO PRODUCTO")

    # 1. Validar Nombre
    nombre = input("Nombre del producto: ").strip()
    if not validar_texto(nombre):
        print("❌ Error: El nombre debe tener al menos 3 caracteres.")
        return

    # 2. Seleccionar Categoría
    print("\n📂 Categorías disponibles:")
    for k, v in CATEGORIAS.items():
        print(f"{k}. {v}")
    
    cat_opcion = input("Seleccione el número de categoría: ").strip()
    if not cat_opcion.isdigit() or int(cat_opcion) not in CATEGORIAS:
        print("❌ Error: Categoría no válida.")
        return
    categoria = CATEGORIAS[int(cat_opcion)]

    # 3. Validar Precio
    precio_in = input("Precio: ").strip()
    if not validar_precio(precio_in):
        print("❌ Error: El precio debe ser un número positivo.")
        return

    # --- NORMALIZACIÓN Y GUARDADO ---
    sku = contadores["sku"]
    
    # Aquí normalizamos: nombre en formato Título
    productos[sku] = {
        "nombre": nombre.title(), 
        "categoria": categoria,
        "precio": int(precio_in),
        "stock": 0,
        "estado": "SIN STOCK"
    }

    contadores["sku"] += 1
    print(f"\n✅ ¡{nombre.title()} registrado con éxito! SKU: {sku}")

def listar_productos(productos):
    print("\n----------------------------------------------------------------------")
    # Le damos un ancho fijo a cada título para que coincida con los datos
    print("SKU  | PRODUCTO             | PRECIO       | STOCK   | ESTADO")
    print("----------------------------------------------------------------------")

    if not productos:
        print("No hay productos registrados aún.")
    else:
        for sku in productos:
            p = productos[sku]
            precio_clp = "$" + format(p["precio"], ",").replace(",", ".")
            
            # .ljust(20) rellena con espacios hasta que el texto tenga 20 caracteres
            nombre_col = p["nombre"].ljust(20)
            precio_col = precio_clp.ljust(12)
            stock_col = str(p["stock"]).ljust(7)
            sku_col = str(sku).ljust(4)

            print(f"{sku_col} | {nombre_col} | {precio_col} | {stock_col} | {p['estado']}")

    print("----------------------------------------------------------------------\n")