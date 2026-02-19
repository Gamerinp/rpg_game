from personaje_base import Personaje


class Guerrero(Personaje):

    def __init__(self, name: str, health: int, damage: int, points: int, espada_bonus:int = 15) -> None:
        super().__init__(name, health, damage, points)
        self.espada_bonus = espada_bonus

    def use_especial(self, target):
        total_damage = self.espada_bonus + self.damage
        target.recive_damage(total_damage)
