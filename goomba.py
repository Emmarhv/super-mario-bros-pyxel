import pyxel
import random
from koopa import Koopa
from fish import Fish


class Goomba:
    def __init__(self, x: int, y: int, direction: str, mario):
        self.x = x
        self.direction = direction
        self.life = 1
        self.sprite = (0, 32, 48, 16, 16)
        self.width = self.sprite[3]
        self.height = self.sprite[4]
        self.y = y - self.height
        self.contacted = False

        self.startingX = x
        self.startingY = y - self.height
        self.xvar = 0
        self.i = 0
        self.rightBlock = 0
        self.leftBlock = 0

        self.moving = True
        self.mario = mario
        self.framecount = 0
        self.type = "enemy"
        self.death_frames = 10

    def move(self):
        """Moves from left to right and vice-versa until
        it contacts a wall, where it changes direction"""
        self.x = self.startingX - self.xvar - self.i
        if self.life > 0:
            if self.rightBlock > 0:
                self.direction = "left"
            elif self.leftBlock > 0:
                self.direction = "right"
            if self.direction == "left":
                self.i += 0.5
            else:
                self.i -= 0.5

    def collision(self, objects: list):
        right, left = 0, 0
        for object in objects:
            if object.x == self.x + self.width and (
                    object.y + object.height > self.y >= object.y or
                    object.y < self.y + self.height <= object.y + object.height) and\
                    self.x <= object.x + object.width:
                right += 1
            if object.x + object.width == self.x and (
                    object.y + object.height > self.y >= object.y or
                    object.y < self.y + self.height <= object.y + object.height) and\
                    self.x >= object.x:
                left += 1

        self.rightBlock = right
        self.leftBlock = left

    def death(self):
        if self.life < 1:
            self.death_frames -= 1
            self.sprite = (1, 0, 80, 16, 16)
            if self.death_frames == 0:
                self.y = - self.height

    def animate(self, Sprites=((0, 32, 48, 16, 16), (1, 32, 48, 16, 16))):
        if self.framecount % 10 == 0:
            if self.sprite == Sprites[0]:
                self.sprite = Sprites[1]
            elif self.sprite == Sprites[1]:
                self.sprite = Sprites[0]

    def update(self, xvar: int, blockObjects: list, mario, framecount: int, enemyObjects, c_objects, width, height):
        self.xvar = xvar
        self.move()
        self.collision(blockObjects)
        self.death()
        self.framecount = framecount
        self.mario = mario
        self.animate()
        self.generate(enemyObjects=enemyObjects, c_objects=c_objects, width=width, height=height, mario=mario)
        self.removing(enemyObjects)

    def draw(self):
        pyxel.blt(self.x, self.y, self.sprite[0],
                  self.sprite[1], self.sprite[2], - self.sprite[3],
                  self.sprite[4], colkey=12)

    def removing(self, enemyObjects):
        """Removes enemies when they're on the left of the screen"""
        for enemy in enemyObjects:
            if enemy.x + enemy.startingX < enemy.xvar:
                enemyObjects.remove(enemy)

    def generate(self, enemyObjects, c_objects, width, height, mario):
        """Randomly generates enemies when the enemy list is shorter than 4.
        Most probable(0-50) is goomba, next is koopa(51-75) and fish(76-100)"""
        if len(enemyObjects) < 4:
            enemy = random.randint(0, 100)
            if enemy <= 50:
                enemyObjects.append(Goomba(width, height - 16 * 2, "left", mario=mario))
                c_objects.append(Goomba(width, height - 16 * 2, "left", mario=mario))
            elif 50 < enemy <= 75:
                enemyObjects.append(Koopa(width, height - 16 * 2, "left", mario=mario))
                c_objects.append(Koopa(width, height - 16 * 2, "left", mario=mario))
            else:
                enemyObjects.append(Fish(width, height - 16 * 2, "left", mario=mario))
                c_objects.append(Fish(width, height - 16 * 2, "left", mario=mario))