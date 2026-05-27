import pyxel


class Background:
    def __init__(self, x: int, y: int, sprite: str):
        self.x = x
        self.y = y
        self.xvar = 0
        if sprite == "bush":
            self.sprite = (0, 16, 88, 48, 16)
        elif sprite == "cloud":
            self.sprite = (0, 16, 64, 3 * 16, 24)
        elif sprite == "block":
            self.sprite = (0, 32, 104, 16, 16)
        self.startingX = x
        self.width = self.sprite[3]

    def update(self, xvar: int):
        self.xvar = xvar
        self.x = self.startingX - self.xvar
        if self.x + self.width <= 0:
            self.startingX += 250 + self.width

    def draw(self):
        pyxel.blt(self.x, self.y, self.sprite[0],
                  self.sprite[1], self.sprite[2], self.sprite[3],
                  self.sprite[4], colkey=13)
