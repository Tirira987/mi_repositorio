
# ARCHIVO PRINCIPAL - EJECUCIÓN POO

from mascota import Mascota

if __name__ == "__main__":
    print("--- Sistema de Gestión de Mascotas (Enfoque POO) ---\n")
    
    mascota1 = Mascota("Firulais", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)
    
    # Objeto 1
    print("[Datos de la Mascota 1]")
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()
    print("-" * 40)
    
    #  Objeto 2
    print("[Datos de la Mascota 2]")
    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
    print("-" * 40)