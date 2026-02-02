# =====================================
# GESTIÓN DE INVENTARIO (ENTRADAS/SALIDAS)
# =====================================

def actualizar_stock(productos):
    print("\n" + "╔" + "═"*38 + "╗")
    print("║      🔄 MOVIMIENTOS DE BODEGA        ║")
    print("╚" + "═"*38 + "╝")

    # 1. Búsqueda por SKU
    sku_in = input("🔢 Ingrese SKU del producto: ").strip()
    if not sku_in.isdigit() or int(sku_in) not in productos:
        print("\n❌ Error: El SKU no existe.")
        return

    p = productos[int(sku_in)]
    
    # Menú de selección visual
    while True:
        # Bloque de información del producto
        print("\n" + "┌" + "─"*30 + "┐")
        print(f"  📦 PRODUCTO : {p['nombre']}")
        print(f"  📊 STOCK    : {p['stock']}")
        print("└" + "─"*30 + "┘")
        
        # Menú de opciones con iconos
        print("  Seleccione una acción:")
        print("  1️⃣  Entrada (+)")
        print("  2️⃣  Salida  (-)")
        print("  3️⃣  Cancelar y volver")
        print("-" * 32)
        
        opcion = input("👉 Opción: ").strip()

        if opcion == "3":
            print("\n🚫 Operación cancelada.")
            break 

        if opcion not in ["1", "2"]:
            print("\n⚠️ Opción inválida, elija 1️⃣, 2️⃣ o 3️⃣.")
            continue

        # Bucle para corregir la cantidad si hay error
        while True:
            cant_in = input(f"\n📥 Ingrese cantidad para {'ENTRADA' if opcion == '1' else 'SALIDA'}: ").strip()
            
            if not cant_in.isdigit() or int(cant_in) <= 0:
                print("❌ Ingrese un número válido mayor a 0.")
                continue
            
            cantidad = int(cant_in)

            # Lógica de Salida con validación de error
            if opcion == "2" and cantidad > p["stock"]:
                print(f"\n❌ ERROR: No hay suficiente stock (Tienes {p['stock']}).")
                print("¿Qué desea hacer?")
                print("1. Corregir cantidad")
                print("2. Cambiar tipo de movimiento (Entrada/Salida)")
                print("3. Salir al menú principal")
                
                reintento = input("👉 Elija: ").strip()
                if reintento == "1":
                    continue # Vuelve a pedir la cantidad
                elif reintento == "2":
                    break    # Sale del bucle de cantidad para volver a elegir movimiento
                else:
                    return   # Sale de toda la función
            
            # Si llegamos aquí, el movimiento es válido
            if opcion == "1":
                p["stock"] += cantidad
                print(f"\n✅ ¡Éxito! Se sumaron {cantidad} unidades.")
            else:
                p["stock"] -= cantidad
                print(f"\n✅ ¡Éxito! Se restaron {cantidad} unidades.")

            # Actualizar estado y finalizar
            p["estado"] = "ACTIVO" if p["stock"] > 0 else "SIN STOCK"
            print(f"📊 NUEVO TOTAL: {p['stock']} ({p['estado']})")
            return # Termina la función y vuelve al menú principal