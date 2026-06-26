# Función que saluda a una persona
def saludar(nombre):
    return f"Hola, {nombre}! Bienvenido a ML."

if __name__ == '__main__':
    mensaje = saludar("Estudiante")
    print(mensaje)
    print("Estoy en staging")