
# CLASE MASCOTA - ENFOQUE ORIENTADO A OBJETOS

class Mascota:
    
    def __init__(self, nombre, especie, edad):
        
        self.nombre = nombre       # Atributo: Nombre de la mascota
        self.especie = especie     # Atributo: Especie de la mascota
        self.edad = edad           # Atributo: Edad de la mascota

    def mostrar_informacion(self):
        
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        
        especie_clean = self.especie.lower()
        if "perro" in especie_clean:
            print(f"{self.nombre} dice: ¡Guau guau!")
        elif "gato" in especie_clean:
            print(f"{self.nombre} dice: ¡Miau miau!")
        else:
            print(f"{self.nombre} hace un sonido nativo de su especie.")