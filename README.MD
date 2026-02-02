# 📦 Informe Técnico: Sistema de Gestión de Inventario (SGI)

## 📝 1. Introducción
Este proyecto es una solución integral para la administración de existencias, desarrollada bajo el paradigma de **Programación Modular** en Python. El sistema permite gestionar productos, controlar movimientos de stock (entradas/salidas) y administrar el acceso mediante roles. La arquitectura se diseñó para separar la lógica de negocio de la interfaz, garantizando un código limpio y escalable.


## 💻 2. Especificaciones del Entorno de Desarrollo
Para garantizar la reproducibilidad del sistema, se detallan las herramientas utilizadas:

* **Sistema Operativo:** Windows 10 Pro (Windows_NT x64 10.0.19045)
* **Editor de Código:** Visual Studio Code v1.108.2
* **Intérprete de Lenguaje:** Python 3.10+ (Extensión v2026.0.0)
* **Entorno de Ejecución:** Node.js 22.21.1 / Electron 39.2.7


## 📂 3. Estructura de Archivos y Paquetes
El sistema utiliza una organización modular para separar responsabilidades:

| Archivo | Función Técnica |
| :--- | :--- |
| `main.py` | **Orquestador:** Gestiona el bucle principal y la navegación del menú. |
| `datos.py` | **Persistencia Volátil:** Almacena diccionarios de productos y usuarios. |
| `productos.py`| **Gestión de Catálogo:** Registro, visualización y formato de productos. |
| `inventario.py`| **Motor Operativo:** Lógica aritmética para movimientos de bodega. |
| `validaciones.py` | **Capa de Seguridad:** Filtra entradas de datos incorrectas. |
| `validacionusuarios.py`| **Módulo de Acceso:** Autenticación y control de privilegios. |
| `__init__.py` | Define la carpeta como un paquete de Python. |
| `__pycache__` | Almacena el Bytecode optimizado para la carga rápida. |


## 🔑 4. Credenciales de Prueba y Control de Acceso
El sistema evalúa el estado (**activo/inactivo**) y el **rol** para definir permisos:

| Usuario | Correo | Rol | Estado | Resultado Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **Ana García** | `ana@mail.com` | Admin | ✅ Activo | Acceso total al sistema. |
| **Luis Pérez** | `luis@mail.com` | Usuario | ❌ Inactivo | **Acceso denegado** (Bloqueo). |
| **Pedro Soto** | `pedro@mail.com` | Invitado | ✅ Activo | Solo lectura (Sin edición). |

> [!IMPORTANT]
> **Prueba de Seguridad:** Al intentar ingresar con `luis@mail.com`, el sistema detecta `"activo": False` y deniega el inicio de sesión automáticamente.


## 🛠️ 5. Análisis Detallado de Funciones y Comandos

### A. Módulo de Autenticación (`validacionusuarios.py`)
* `for u in usuarios:`: Implementa una **búsqueda lineal** para validar credenciales.
* `.strip().lower()`: Normaliza entradas eliminando espacios y forzando minúsculas.
* `.capitalize()`: Estandariza nombres propios para la interfaz.
* **Lógica de Bloqueo**: Si `u["activo"]` es `False`, retorna `None`, impidiendo el paso al menú principal.
* **Comando de Salida**: Si se digita **"0"** en el login, se aborta el proceso de entrada de forma segura.


### B. Gestión de Catálogo (`productos.py`)
* `.ljust(ancho)`: Alineación a la izquierda para tablas de consola simétricas.
* **f-strings**: Estructura de filas dinámicas: `f"| {nombre.ljust(20)} |"`.
* **Formateo de Moneda**: Combinación de `format(precio, ",")` y `.replace()` para mostrar valores como `$1.250.000`.


### C. Lógica de Inventario (`inventario.py`)
* **Validación de Límites**: Chequeo `cantidad_solicitada <= stock_actual` para prevenir saldos negativos.
* **Asignación Compuesta (`+=`, `-=`)**: Actualización eficiente de valores numéricos.
* **Estados Automáticos**: Disparador que cambia el estado a `"SIN STOCK"` cuando el valor llega a 0.


### D. Seguridad de Entradas (`validaciones.py`)
* `.isdigit()`: Método crítico que evita errores de tipo `ValueError` al validar que el texto sea numérico antes de convertirlo a entero.
* **Retornos Booleanos**: Permite a los bucles de `main.py` decidir si reintentar la solicitud de datos.


### E. Controlador Principal (`main.py`)
* `while True:`: Mantiene el programa en ejecución continua.
* `if __name__ == "__main__":`: Asegura que el script sea el punto de entrada oficial.
* **Opción de Salida "0"**: Uso del comando `break` para finalizar el proceso de forma controlada.
* **Control de Roles**: Condicionales que restringen el acceso a funciones de escritura según el perfil del usuario.


## 📈 6. Escalabilidad del Sistema
La arquitectura modular del SGI fue diseñada bajo principios que permiten su expansión sin comprometer la integridad del código base:

* **Escalabilidad de Almacenamiento:** El sistema está preparado para migrar de diccionarios locales (`datos.py`) a una base de datos relacional (como SQLite o PostgreSQL) reemplazando únicamente el módulo de persistencia, sin afectar la lógica de `main.py`.
* **Escalabilidad Funcional:** Gracias al desacoplamiento, es posible añadir nuevos módulos (ej: `reportes.py` para generar PDFs o `ventas.py` para facturación) simplemente importándolos en el controlador principal.
* **Integración de API:** La estructura de las funciones de validación y productos permite que el sistema pueda transformarse fácilmente en una API REST si en el futuro se requiere una interfaz web o móvil.



## 🚀 7. Conclusión
Este sistema destaca por su **robustez y modularidad**. Al separar responsabilidades en archivos independientes, se facilita la auditoría y el mantenimiento. La implementación de limpiezas de strings, validaciones de tipo de dato y control de estados activos, refleja un estándar de desarrollo profesional. El diseño no solo resuelve las necesidades actuales de inventario, sino que establece una base sólida y escalable para futuras expansiones tecnológicas.