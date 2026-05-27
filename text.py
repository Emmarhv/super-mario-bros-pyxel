import pyxel


class Text:
    def __init__(self, x, y, mario, color: int, maxTime):
        self.mario = mario
        self.maxTime = maxTime
        self.score = self.mario.score
        self.coins = self.mario.coins
        self.life = self.mario.life
        self.time = self.maxTime
        self.x = x
        self.y = y
        self.color = color

    def update(self, framecount: int):
        """Updates along Mario"""
        self.score = self.mario.score
        self.coins = self.mario.coins
        self.life = self.mario.life
        self.time = self.maxTime - framecount // 60
        if self.time <= -1:
            self.time = 0

    def draw(self):
        """Represents all texts with a black shadow"""
        # score
        pyxel.text(self.x + 15 + 1, self.y + 6 + 1, "MARIO", 0)
        pyxel.text(self.x + 15 + 1, self.y + 14 + 1, str(self.score), 0)
        pyxel.text(self.x + 15, self.y + 6, "MARIO", self.color)
        pyxel.text(self.x + 15, self.y + 14, str(self.score), self.color)
        # world
        pyxel.text(self.x + 120 + 1, self.y + 6 + 1, "WORLD\n 1-1", 0)
        pyxel.text(self.x + 120, self.y + 6, "WORLD\n 1-1", self.color)
        # coins
        pyxel.blt(self.x + 55, self.y + 3, 1, 16, 64, 16, 16, colkey=6)
        pyxel.text(self.x + 75 + 1, 12 + 1, "x" + str(self.coins), 0)
        pyxel.text(self.x + 75, 12, "x" + str(self.coins), self.color)
        # lives
        pyxel.blt(self.x + 155, self.y + 3, 1, 0, 64, 16, 16, colkey=6)
        pyxel.text(self.x + 175 + 1, 12 + 1, "x" + str(self.life), 0)
        pyxel.text(self.x + 175, 12, "x" + str(self.life), self.color)
        # time
        pyxel.text(self.x + 200 + 1, self.y + 6 + 1, "TIME", 0)
        pyxel.text(self.x + 200 + 1, self.y + 14 + 1, str(self.time), 0)
        pyxel.text(self.x + 200, self.y + 6, "TIME", self.color)
        pyxel.text(self.x + 200, self.y + 14, str(self.time), self.color)