# Tarea Semana 2 - Programación Orientada a Objetos
# Definición de la Clase (el molde del objeto)
class Mascota:
    # El constructor para inicializar los atributos
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre      # Atributo 1: Nombre de la mascota
        self.especie = especie    # Atributo 2: Tipo de animal
        self.edad = edad          # Atributo 3: Edad de la mascota

    # Método 1: Hace que la mascota realice un sonido
    def hacer_sonido(self):
        if self.especie.lower() == "perro":
            print(f"{self.nombre} dice: ¡Guau guau!")
        elif self.especie.lower() == "gato":
            print(f"{self.nombre} dice: ¡Miau miau!")
        else:
            print(f"{self.nombre} hace un sonido de {self.especie}.")

    # Método 2: Modifica la edad de la mascota aumentándole 1 año
    def celebrar_cumpleanos(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños {self.nombre}! Ahora tienes {self.edad} años.")


# Creación de Objetos (instancias de la clase Mascota)
mascota1 = Mascota("Lucas", "Perro", 3)
mascota2 = Mascota("Luna", "Gato", 2)

# Ejecución del programa para mostrar que funciona
print("--- DATOS DE LAS MASCOTAS ---")
print(f"Mascota 1: {mascota1.nombre}, es un {mascota1.especie} de {mascota1.edad} años.")
print(f"Mascota 2: {mascota2.nombre}, es un {mascota2.especie} de {mascota2.edad} años.")

print("\n--- EJECUTANDO LOS MÉTODOS ---")
mascota1.hacer_sonido()
mascota2.hacer_sonido()

mascota1.celebrar_cumpleanos()