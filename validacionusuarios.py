# =====================================
# VALIDACIÓN Y GESTIÓN DE USUARIOS
# =====================================

usuarios = [
    {"nombre": "Ana", "apellido": "García", "mail": "ana@mail.com", "rol": "Admin", "activo": True},
    {"nombre": "Luis", "apellido": "Pérez", "mail": "luis@mail.com", "rol": "Usuario", "activo": False},
    {"nombre": "Pedro", "apellido": "Soto", "mail": "pedro@mail.com", "rol": "Invitado", "activo": True},
    {"nombre": "Sofía", "apellido": "Díaz", "mail": "sofia@mail.com", "rol": "Usuario", "activo": False}
]

def validar_usuario():
    # "Limpieza" visual básica con saltos de línea
    print("\n" * 5)
    print("="*40)
    print("       SISTEMA DE INVENTARIO")
    print("          INICIO DE SESIÓN")
    print("="*40)
    print("(Escriba '0' en cualquier campo para salir)")

    while True:
        nombre = input("\n👤 Nombre: ").strip().capitalize()
        if nombre == "0": return None

        apellido = input("👤 Apellido: ").strip().capitalize()
        if apellido == "0": return None

        correo = input("📧 Correo: ").strip().lower()
        if correo == "0": return None

        # Buscamos al usuario en la lista
        usuario_encontrado = None
        for u in usuarios:
            if u["nombre"] == nombre and u["apellido"] == apellido and u["mail"] == correo:
                usuario_encontrado = u
                break

        if usuario_encontrado:
            # Verificamos si está ACTIVO
            if not usuario_encontrado["activo"]:
                print(f"\n⛔ ACCESO DENEGADO: {nombre} {apellido} se encuentra INACTIVO.")
                return None # Retornamos None para que el main cierre el programa
            
            print(f"\n✅ ¡Bienvenido/a {nombre} {apellido}!")
            return usuario_encontrado # Retornamos el diccionario completo del usuario
        else:
            print("\n❌ Datos incorrectos. Intente de nuevo o presione '0' para salir.")