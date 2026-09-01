
entero = 10
decimal = 5.7
cadena_num = "25"

# Conversiones
int_a_float = float(entero)
float_a_int = int(decimal)
str_a_int = int(cadena_num)
print(f"Conversiones: {int_a_float}, {float_a_int}, {str_a_int}")

# --- 2. Multilíneas de cadenas ---
print(f"-----------------------")

texto = """hola esto es un texto ejecutado en phyton."""
print(texto)

# --- 3. Función len(
print(f"Longitud del texto: {len(texto)}")

# --- 4. Sub cadenas (Slicing) ---
n = 4
primeros_n = texto[:n]          # Primeros n caracteres
en_medio = texto[4:14]          # Caracteres del medio
ultimos_n = texto[-n:]          # Últimos n caracteres
print(f"Primeros {n}: {primeros_n} | Medio: {en_medio} | Últimos {n}: {ultimos_n}")

# --- 5. Métodos de cadenas ---
print(f"Upper: {texto.upper()}")
print(f"Lower: {texto.lower()}")

texto_espacios = "   Hola Mundo   "
print(f"Strip: '{texto_espacios.strip()}'")

print(f"Replace: {texto.replace('ejecutado', 'Hecho')}")

frase = "Python,Git,PyCharm"
print(f"Split: {frase.split(',')}")

# --- 6. Formato F-String ---
nombre = "Santiago"
edad = 20
print(f"Hola, mi nombre es {nombre} y tengo {edad} años.")