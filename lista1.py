class Personaje:
    def __init__(self, nombre, sexo, clase, vida, mana, energia):
        self.nombre = nombre
        self.sexo = sexo
        self.clase = clase
        self.vida = vida
        self.mana = mana
        self.energia = energia
        self.arma = None  # Se añadirá después de la selección

    def __str__(self):
        return f"Nombre: {self.nombre}, Sexo: {self.sexo}, Clase: {self.clase}, Vida: {self.vida}, Maná: {self.mana}, Energía: {self.energia}, Arma: {self.arma}"

# Clases específicas de personajes
class Bandido(Personaje):
    def __init__(self, nombre, sexo):
        super().__init__(nombre, sexo, "Bandido", vida=100, mana=50, energia=150)

class Arquero(Personaje):
    def __init__(self, nombre, sexo):
        super().__init__(nombre, sexo, "Arquero", vida=80, mana=70, energia=120)

class Mago(Personaje):
    def __init__(self, nombre, sexo):
        super().__init__(nombre, sexo, "Mago", vida=60, mana=150, energia=80)

# Crear una lista de armas
armas = ["Espada", "Arco", "Báculo", "Daga", "Hacha"]

# Menú de selección de armas
def seleccionar_arma(personaje):
    print("\nSelecciona un arma para tu personaje:")
    for i, arma in enumerate(armas, start=1):
        print(f"{i}. {arma}")

    while True:
        try:
            opcion = int(input("\nIngresa el número del arma que deseas seleccionar: "))
            if 1 <= opcion <= len(armas):
                personaje.arma = armas[opcion - 1]
                print(f"\nHas seleccionado el arma: {personaje.arma}")
                break
            else:
                print("Por favor, selecciona un número válido.")
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número.")

# Menú de selección de personajes
def mostrar_menu():
    print("\nSelecciona una clase para tu personaje:")
    clases = [Bandido, Arquero, Mago]
    for i, clase in enumerate(clases, start=1):
        print(f"{i}. {clase.__name__}")

    while True:
        try:
            opcion = int(input("\nIngresa el número de la clase que deseas seleccionar: "))
            if 1 <= opcion <= len(clases):
                clase_seleccionada = clases[opcion - 1]
                nombre = input("\nIngresa un nombre para tu personaje: ")
                sexo = input("Ingresa el sexo de tu personaje (Masculino/Femenino): ")
                personaje = clase_seleccionada(nombre, sexo)
                print(f"\nHas creado el personaje: {personaje}")
                seleccionar_arma(personaje)
                print(f"\nPersonaje final: {personaje}")
                break
            else:
                print("Por favor, selecciona un número válido.")
        except ValueError:
            print("Entrada inválida. Por favor, ingresa un número.")

# Ejecutar el menú
mostrar_menu()
