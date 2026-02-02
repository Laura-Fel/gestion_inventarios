# =====================================
# MAIN - SISTEMA DE GESTIÓN DE INVENTARIO
# =====================================

from validacionusuarios import validar_usuario
from datos import productos, contadores
from productos import registrar_producto, listar_productos
from inventario import actualizar_stock

def ejecutar_sistema():
    # 1. Intentar validar al usuario
    usuario_activo = validar_usuario()

    # 2. Si el usuario es None (porque puso 0 o está inactivo), el programa muere aquí
    if usuario_activo is None:
        print("\n👋 Saliendo del sistema...")
        return # Aquí termina el programa y te devuelve al prompt de Windows/Mac

    # 3. Si llegamos aquí, hay un usuario activo. Iniciamos el menú.
    while True:
        print("\n" + "="*45)
        print(f" 📦 MENÚ PRINCIPAL | Usuario: {usuario_activo['nombre']}")
        print(f" Rol: {usuario_activo['rol']}")
        print("="*45)
        print("1️⃣  Registrar Nuevo Producto")
        print("2️⃣  Ver Inventario Completo")
        print("3️⃣  Gestión de Inventario")
        print("4️⃣  Cerrar Sesión y Salir")
        print("="*45)

        opcion = input("👉 Seleccione una opción: ").strip()

        if opcion == "1":
            if usuario_activo["rol"] == "Invitado":
                print("\n🚫 ERROR: Los Invitados no tienen permiso para registrar.")
            else:
                registrar_producto(productos, contadores)

        elif opcion == "2":
            listar_productos(productos)
            input("\nPresione Enter para volver al menú...")

        elif opcion == "3":
            if usuario_activo["rol"] == "Invitado":
                print("\n🚫 ERROR: Los Invitados no tienen permiso para mover stock.")
            else:
                actualizar_stock(productos)

        elif opcion == "4":
            print(f"\n👋 ¡Hasta pronto, {usuario_activo['nombre']}!")
            break # Sale del bucle while y termina el programa
        else:
            print("\n⚠️ Opción inválida. Elija entre 1 y 4.")

if __name__ == "__main__":
    ejecutar_sistema()