class Combate:

    def __init__(self, jugador,enemigo):
        self.enemigo = enemigo
        self.jugador = jugador

    def iniciar_combate(self):

        while self.jugador.is_alive() and self.enemigo.is_alive():

            print("\n------ ESTADO ACTUAL ------")
            print(f"\nla vida de {self.jugador.name} es: {self.jugador.health}HP \nla vida de el enemigo es: {self.enemigo.health}HP")

            try:
                option = int(input("\n1)ATAQUE NORMAL \n2)HABILIDAD ESPECIAL\n Elige una opcion:"))
            except ValueError:
                print("\n!!!Opcion incorrecta. Pierdes el turno!!!")
                option = 0

            if option == 1:
                self.jugador.attack(self.enemigo)

            elif option == 2:
                self.jugador.use_especial(self.enemigo)

            else:
                    print("\n!!!Opcion incorrecta. Pierdes el turno!!!")

            if self.enemigo.is_alive():
                print("\nEnemigo contrataca!")
                self.enemigo.attack(self.jugador)

        if self.jugador.is_alive():
            print("\n------ COMBATE TERMINADO ------")
            self.jugador.points += 10
            print("Has derrotado al enemigo ahora tienes:", self.jugador.points, " puntos")
        else:
            print("Has sido derrotado")