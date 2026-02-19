from personaje_base import Personaje

class Arquero(Personaje):

    def __init__(self, name: str, health: int, damage: int, points: int, tiro_bonus:int = 10) -> None:
        super().__init__(name,health,damage,points)
        self.tiro_bonus = tiro_bonus

    def use_especial(self, target):
        total_damage = self.tiro_bonus + self.damage
        target.recive_damage(total_damage)
