def validar_texto(texto):
    """Verifica que no esté vacío y tenga al menos 3 caracteres."""
    # .strip() elimina espacios sobrantes para que no engañen al sistema
    return len(texto.strip()) >= 3

def validar_precio(precio):
    """Verifica que sea un número y no sea negativo."""
    if precio.isdigit():
        return int(precio) >= 0
    return False

def validar_sku(sku, productos):
    """Verifica que el SKU sea un número y exista en el diccionario."""
    if sku.isdigit():
        return int(sku) in productos
    return False

def validar_stock(cantidad):
    """Verifica que la cantidad sea un número y sea 0 o más."""
    if cantidad.isdigit():
        return int(cantidad) >= 0
    return False