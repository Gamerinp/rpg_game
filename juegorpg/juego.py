from combate import Combate
from mago import Mago
from guerrero import Guerrero
from arquero import Arquero
from personaje_base import Personaje


class Juego:

    def __init__(self):
        self.jugador = None

    def crear_jugador(self):
        print("Elige tu clase:")
        print("1) Mago")
        print("2) Guerrero")
        print("3) Arquero")

        opcion = int(input("Selecciona opción: "))
        nombre = input("Nombre de tu personaje: ")

        if opcion == 1:
            self.jugador = Mago(nombre, 100, 15, 0)
        elif opcion == 2:
            self.jugador = Guerrero(nombre, 120, 12, 0)
        elif opcion == 3:
            self.jugador = Arquero(nombre, 90, 18, 0)
        else:
            print("Opción inválida. Se crea Guerrero por defecto.")
            self.jugador = Guerrero(nombre, 120, 12, 0)

    def crear_enemigo(self):
        return Personaje("Enemigo", 80, 10, 0)

    def iniciar(self):
        print("=== BIENVENIDO AL JUEGO ===")
        self.crear_jugador()

        enemigo = self.crear_enemigo()
        combate = Combate(self.jugador, enemigo)
        combate.iniciar_combate()

        print("Fin del juego.")