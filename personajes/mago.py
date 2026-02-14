from personaje_base import Player

class Wizard(Player):


    def __init__(self, name:str, life:int, damage:int, fireball:int) -> None:
        super().__init__(name, life, damage)
        self.__fireball = damage

