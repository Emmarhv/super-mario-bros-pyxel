import pyxel


class Koopa:
    def __init__(self, x: int, y: int, direction: str, mario):
        self.x = x
        self.direction = direction
        self.life = 2
        self.type = "enemy"
        self.sprite = (0, 48, 32, 16, 24)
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
        # for animating
        self.a = 0

    def move(self):
        """Moves from left to right and vice-versa until it contacts a wall, where it changes direction.

        When koopa is hit it hides in its shell and when hit it will
        move, when the shell is moving and hit it stops, etc.
        This is done by making the condition of movement that life is a multiple of 2"""
        self.x = self.startingX - self.xvar - self.i
        if self.life % 2 == 0:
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
        if self.life < 2:
            self.y = self.startingY + 8

    def animate(self, sprites=((0, 48, 32, 16, 24), (1, 48, 32, 16, 24)),
                shellSprites=[[1, 16, 80, 16, 16], [1, 32, 80, 16, 16], [1, 48, 80, 16, 16]] ):
        if self.framecount % 7 == 0:
            if self.life == 2:
                if self.sprite == sprites[0]:
                    self.sprite = sprites[1]
                elif self.sprite == sprites[1]:
                    self.sprite = sprites[0]
            if self.life < 2:
                self.a += 1
                if self.a == 3:
                    self.a = 0
                self.sprite = shellSprites[self.a]

    def update(self, xvar: int, blockObjects: list, mario, framecount: int, enemyObjects, c_objects, width, height):
        self.xvar = xvar
        self.move()
        self.collision(blockObjects)
        self.animate()
        self.death()
        self.framecount = framecount
        self.mario = mario

    def draw(self):
        if self.direction == "left":
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], - self.sprite[3],
                      self.sprite[4], colkey=12)
        else:
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], self.sprite[3],
                      self.sprite[4], colkey=12)
