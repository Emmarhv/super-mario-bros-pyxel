import pyxel


class Powerup:
    def __init__(self, blockSpawn, sprite: str):
        self.blockSpawn = blockSpawn
        self.x = self.blockSpawn.x
        self.y = -16
        self.type = sprite
        if sprite == "big_shroom":
            self.sprite = (0, 0, 32, 16, 16)
        elif sprite == "life_shroom":
            self.sprite = (0, 16, 104, 16, 16)
        elif sprite == "coin":
            self.sprite = (1, 16, 64, 16, 16)
        self.height = self.sprite[4]
        self.width = self.sprite[3]
        self.xvar = 0
        self.startingX = blockSpawn.x  # the x it spawns from corresponding to the block it's in
        self.contacted = False
        self.life = 1

    def life_death(self):
        """Makes the object spawn when the block it belongs to is hit from below.
        Also makes the object disappear when it's contacted by Mario"""
        if self.blockSpawn.hit:
            self.y = self.blockSpawn.y - 16 - 1
        if self.contacted:
            self.life -= 1
        if self.life < 1:
            self.y = - self.height

    def update(self, xvar):
        self.xvar = xvar
        self.x = self.startingX - self.xvar
        self.life_death()

    def draw(self):
        pyxel.blt(self.x, self.y, self.sprite[0],
                  self.sprite[1], self.sprite[2], self.sprite[3],
                  self.sprite[4], colkey=6)