class Player:
    def __init__(self, name, health, damage, points):
        self.name = name
        self.health = health
        self.damage = damage
        self.points = points

    def damage(self):
        enemy.health -= self.damage

    def is_alive(self):
        return self.health > 0

    def get_points(self):
        return self.points

class Wizard(Player):


    def __init__(self, name:str, life:int, damage:int,points:int, fireball:int) -> None:
        super().__init__(name, life, damage)
        self.__fireball = damage

class Archer(Player):
    def __init__(self, name:str, health:int, damage:int, points:int) -> None: