class Personaje:
    def __init__(self, name, health, damage, points):
        self.name = name
        self.health = health
        self.damage = damage
        self.points = points

    def is_alive(self):
        return self.health > 0

    def attack(self, target):
        target.recive_damage(self.damage)

    def recive_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.health = 0