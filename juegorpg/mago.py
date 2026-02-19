from personaje_base import Personaje

class Mago (Personaje):


    def __init__(self, name:str, health:int, damage:int, points:int, fireball_bonus:int = 15) -> None:
        super().__init__(name, health, damage, points)
        self._fireball_bonus = fireball_bonus

    def use_especial(self, target):
        total_damage = self._fireball_bonus + self.damage
        target.recive_damage(total_damage)
