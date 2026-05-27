import pyxel


class Blocks:
    def __init__(self, x: int, y: int, sprite: str):
        self.x = x
        self.y = y
        self.type = sprite
        if sprite == "block":
            self.sprite = (0, 0, 16, 16, 16)
        elif sprite == "bbb":  # bbb means breakable brick block
            self.sprite = (0, 32, 104, 16, 16)
        elif sprite == "pipe":
            self.sprite = (0, 32, 0, 32, 32)
        elif sprite == "mystery":
            self.sprite = (0, 16, 0, 16, 16)
        elif sprite == "secret":
            self.sprite = (1, 48, 112, 16, 16)
        elif sprite == "goal":
            self.sprite = (0, 32, 32, 16, 16)
        self.height = self.sprite[4]
        self.width = self.sprite[3]
        self.xvar = 0
        self.startingX = x
        self.contacted = False
        self.life = 1
        self.hit = False
        if self.type == "bbb":
            self.life = 3  # it takes 3 hits to destroy a bbb

    def death(self, mario_overBlock):
        """ Makes breakable brick blocks (bbb) disappear,
        mystery blocks change appearance when hit and
        secret blocks appear"""
        if self.contacted and (self.type == "mystery" or self.type == "bbb" or self.type == "secret")\
                and mario_overBlock > 0:
            self.life -= 1
        if (self.type == "mystery" or self.type == "secret") and self.life < 1:
            self.sprite = (0, 16, 16, 16, 16)
            self.hit = True
        elif (self.type == "bbb") and self.life < 1:
            self.y = - self.height

    def update(self, xvar, mario_overBlock):
        self.xvar = xvar
        self.x = self.startingX - self.xvar
        self.death(mario_overBlock)

    def draw(self):
        pyxel.blt(self.x, self.y, self.sprite[0],
                  self.sprite[1], self.sprite[2], self.sprite[3],
                  self.sprite[4], colkey=12)