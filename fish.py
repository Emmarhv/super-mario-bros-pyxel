import pyxel


class Fish:
    def __init__(self, x: int, y: int, direction: str, mario):
        self.x = x
        self.direction = direction
        self.life = 1
        self.sprite = (0, 0, 0, 16, 16)
        self.type = "enemy"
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
        self.a = 0

    def move(self):
        """Follows Mario around the screen"""
        self.x = self.startingX - self.xvar - self.i
        if self.life > 0:
            if self.mario.x > self.x and self.rightBlock == 0:
                self.moving = True
                self.direction = "right"
                self.i -= 0.5
            elif self.mario.x < self.x and self.leftBlock == 0:
                self.direction = "left"
                self.i += 0.5
                self.moving = True
            elif self.mario.x == self.x:
                self.moving = False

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
            self.y = -self.height

    def animate(self, Sprites = ([0, 0, 0, 16, 16], [1, 0, 96, 16, 16], [1, 16, 96, 16, 16], [1, 0, 96, 16, 16])):
        if self.framecount % 7 == 0:
            self.a += 1
            if self.a == 4:
                self.a = 0
            self.sprite = Sprites[self.a]

    def update(self, xvar: int, blockObjects: list, mario, framecount: int, enemyObjects, c_objects, width, height):
        self.xvar = xvar
        self.move()
        self.collision(blockObjects)
        self.death()
        self.framecount = framecount
        self.mario = mario
        self.animate()

    def draw(self):
        if self.direction == "left":
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], - self.sprite[3],
                      self.sprite[4], colkey=12)
        else:
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], self.sprite[3],
                      self.sprite[4], colkey=12)


