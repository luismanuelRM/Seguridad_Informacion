import string  # contiene alfabetos predefinidos (letras, números, etc.)
from langdetect import detect  # detecta el idioma que se usa
from langdetect.lang_detect_exception import LangDetectException  # ayuda a identifcar el idioma 


# Esto permite que letras roten entre letras y números entre números
LETRAS = string.ascii_lowercase   # "abcdefghijklmnopqrstuvwxyz"
NUMEROS = string.digits           # "0123456789"


def rotar_caracter(caracter, clave, direccion):
    """
    Rota un carácter según la clave y dirección.
    
    - Si es letra → rota dentro de letras
    - Si es número → rota dentro de números
    - Si no → se deja igual (espacios, acentos, símbolos)
    """

    # Determina a qué alfabeto pertenece el carácter
    if caracter in LETRAS:
        alfabeto = LETRAS
    elif caracter in NUMEROS:
        alfabeto = NUMEROS
    else:
        return caracter  # no modificar caracteres especiales

    # Obtiene posición del carácter en su alfabeto
    indice = alfabeto.index(caracter)

    # 🔹 Control de dirección del desplazamiento
    if direccion == "izquierda":
        # Retrocede en el alfabeto
        nuevo = (indice - clave) % len(alfabeto)
    else:
        # Avanza en el alfabeto
        nuevo = (indice + clave) % len(alfabeto)

    # Retorna el nuevo carácter rotado
    return alfabeto[nuevo]


def algoritmo_descifrado(texto_cifrado, clave, direccion="izquierda"):
    """
    Descifra un texto aplicando rotación carácter por carácter.
    
    Recorre todo el texto cifrado y aplica rotación a cada símbolo.
    """

    texto_plano = ""  # aquí se guardará el resultado final

    # Recorremos cada carácter del texto cifrado
    for caracter in texto_cifrado:
        texto_plano += rotar_caracter(caracter, clave, direccion)

    return texto_plano


def fuerza_bruta(texto_cifrado):
    """
    Intenta romper el cifrado César probando:
    
    - todas las claves posibles
    - ambas direcciones (izquierda y derecha)
    
    Usa detección de idioma para decidir cuál resultado es correcto.
    """

    # 🔹 Espacio total de claves
    # 26 letras + 10 números = 36 posibles desplazamientos
    espacio_claves = range(36)

    # Probamos cada clave posible
    for clave in espacio_claves:

        # Probamos ambas direcciones de desplazamiento
        for direccion in ["izquierda", "derecha"]:

            # Intentamos descifrar el texto
            texto_plano = algoritmo_descifrado(texto_cifrado, clave, direccion)

            # Intentamos detectar el idioma del resultado
            try:
                lenguaje = detect(texto_plano)
            except LangDetectException:
                # Si el detector falla, probamos otra clave
                continue

            # Si detecta español, asumimos que es correcto
            if lenguaje == "es":
                print("\nTexto descifrado:", texto_plano)
                print("Clave:", clave)
                print("Dirección:", direccion)
                return

    # Si ninguna clave funciona
    print("No se encontró resultado en español")


# 🔹 Punto de inicio del programa
# Esto se ejecuta solo cuando corres el script directamente
if __name__ == "__main__":

    # Pedimos al usuario el texto cifrado
    texto_cifrado = input("Introduce el texto cifrado:\n").lower().strip()

    # Ejecutamos ataque de fuerza bruta
    fuerza_bruta(texto_cifrado)

    #fuentes usadas 
    
    #freeCodeCamp
    #W3Schools