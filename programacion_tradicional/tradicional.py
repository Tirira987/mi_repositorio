# PROGRAMA 1: PROGRAMACIÓN TRADICIONAL

def registrar_mascota():
   
    print("--- Registro de Mascota (Enfoque Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    edad = int(input("Ingrese la edad de la mascota: "))
    
    # Guardamos los datos 
    mascota = {
        "nombre": nombre,
        "especie": especie,
        "edad": edad
    }
    return mascota

def mostrar_informacion(mascota):
    
    print("\n=======================================")
    print("       INFORMACIÓN DE LA MASCOTA       ")
    print("=======================================")
    print(f"Nombre:  {mascota['nombre']}")
    print(f"Especie: {mascota['especie']}")
    print(f"Edad:    {mascota['edad']} años")
    print("=======================================")

# Flujo principal del programa
if __name__ == "__main__":
    datos_mascota = registrar_mascota()
    mostrar_informacion(datos_mascota)