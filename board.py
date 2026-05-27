from background import Background
from blocks import Blocks
from fish import Fish
from goomba import Goomba
from koopa import Koopa
from powerup import Powerup
from mario import Mario
from text import Text
import pyxel
import random


class Board:
    def __init__(self, w: int, h: int, life=3):
        self.width = w
        self.height = h
        self.framecount = 0
        self.xvar = 0  # xvar is for moving all objects and background when mario is on his right limit

        # calling Mario
        self.mario = Mario(self.width/2, self.height-16*2 - 4, True, life = life, speed=1,
                           board_width=self.width, board_height=self.height)

        # calling background objects
        self.bgObjects = [Background(100, self.height - 48, "bush"),
                          Background(200, self.height - 48, "bush"),
                          Background(275, self.height - 48, "bush"),
                          Background(75, self.height - 200, "cloud"),
                          Background(200, self.height - 100, "cloud"),
                          Background(300, self.height - 150, "cloud")]
        for i in range(75 + 1):  # 75 floor blocks per row
            self.bgObjects.append(Background(i*16, self.height - 16, "block"))
            self.bgObjects.append(Background(i * 16, self.height - 16*2, "block"))

        # calling block objects
        self.blockObjects = [Blocks(0, self.height - 5 * 16, "secret"),
                             Blocks(100, self.height - 5 * 16, "mystery"),
                             Blocks(16*10, self.height - 5 * 16 - 1, "bbb"),
                             Blocks(16*11, self.height - 5 * 16 - 1, "mystery"),
                             Blocks(16*12, self.height - 5 * 16 - 1, "block"),
                             Blocks(16*13, self.height - 5 * 16 - 1, "mystery"),
                             Blocks(16*14, self.height - 5 * 16 - 1, "bbb"),
                             Blocks(16*17, self.height - 4 * 16, "pipe"),
                             Blocks(16*12, self.height - 8 * 16 - 2, "mystery"),
                             # second screen -[8]
                             Blocks(16*25, self.height - 6 * 16, "pipe"),
                             Blocks(16 * 25, self.height - 4 * 16, "pipe"),
                             Blocks(16*24, self.height - 5 * 16 - 1, "secret"),
                             # third screen
                             Blocks(16 * 30, self.height - 5 * 16 - 1, "bbb"),
                             Blocks(16 * 31, self.height - 5 * 16 - 1, "mystery"),
                             Blocks(16 * 32, self.height - 5 * 16 - 1, "bbb"),
                             Blocks(16 * 34, self.height - 8 * 16 - 1, "block"),
                             Blocks(16 * 35, self.height - 8 * 16 - 1, "block"),
                             Blocks(16 * 36, self.height - 8 * 16 - 1, "block"),
                             Blocks(16 * 37, self.height - 8 * 16 - 1, "block"),
                             Blocks(16 * 38, self.height - 8 * 16 - 1, "block"),
                             Blocks(16 * 39, self.height - 8 * 16 - 1, "mystery"),
                             Blocks(16 * 36, self.height - 4 * 16, "pipe"),
                             # fourth screen - [21]
                             Blocks(16 * 43, self.height - 5 * 16 - 1, "block"),
                             Blocks(16 * 44, self.height - 5 * 16 - 1, "block"),
                             Blocks(16 * 45, self.height - 5 * 16 - 1, "mystery"),
                             Blocks(16 * 46, self.height - 5 * 16 - 1, "block"),
                             Blocks(16 * 47, self.height - 5 * 16 - 1, "block"),
                             Blocks(16 * 50, self.height - 7 * 16, "bbb"),
                             Blocks(16 * 54, self.height - 7 * 16, "mystery"),
                             Blocks(16 * 58, self.height - 7 * 16, "bbb"),
                             Blocks(16 * 61, self.height - 4 * 16, "pipe"),
                             # 30
                             Blocks(1125, self.height - 3 * 16, "goal")]

        # calling enemies
        self.enemyObjects = [Goomba(250, self.height - 16 * 2, "left", mario=self.mario),
                             Koopa(400, self.height - 16 * 2, "left", mario=self.mario),
                             Goomba(500, self.height - 16 * 2, "left", mario=self.mario),
                             Fish(700, self.height - 16 * 2, "left", mario=self.mario),
                             Goomba(750, self.height - 16 * 2, "right", mario=self.mario),
                             Koopa(800, self.height - 16 * 2, "right", mario=self.mario),
                             Fish(1500, self.height - 16 * 2, "left", mario=self.mario)]

        # calling powerups
        self.pupObjects = [Powerup(self.blockObjects[0], "life_shroom"),
                           Powerup(self.blockObjects[8], "big_shroom"),
                           Powerup(self.blockObjects[1], "coin"),
                           Powerup(self.blockObjects[3], "coin"),
                           Powerup(self.blockObjects[5], "coin"),
                           Powerup(self.blockObjects[11], "life_shroom"),
                           Powerup(self.blockObjects[13], "coin"),
                           Powerup(self.blockObjects[20], "big_shroom"),
                           Powerup(self.blockObjects[24], "coin"),
                           Powerup(self.blockObjects[27], "coin"),
                           Powerup(self.blockObjects[28], "big_shroom"),
                           Powerup(self.blockObjects[29], "coin")]

        # joining block, enemy and powerup objects for contacts and collisions
        self.c_objects = []
        for block in self.blockObjects:
            self.c_objects.append(block)
        for enemy in self.enemyObjects:
            self.c_objects.append(enemy)
        for powerup in self.pupObjects:
            self.c_objects.append(powerup)

        # calling text
        self.text = Text(0, 0, self.mario, color=7, maxTime=300)

    def update(self):
        pyxel.cls(6)
        if pyxel.btnp(pyxel.KEY_Q):
            pyxel.quit()
        self.framecount += 1  # adds one every frame for the time counter and animation
        self.xvar = self.mario.xvar  # updating x-variance

        # updating background objects
        for bg in self.bgObjects:
            bg.update(self.xvar)

        # updating blocks
        for block in self.blockObjects:
            block.update(self.xvar, self.mario.block["over"])

        # updating enemies
        for enemy in self.enemyObjects:
            enemy.update(self.xvar, self.blockObjects, mario=self.mario, framecount=self.framecount,
                         enemyObjects=self.enemyObjects, c_objects=self.c_objects, width=self.width, height=self.height)

        # updating powerups
        for powerup in self.pupObjects:
            powerup.update(self.xvar)

        # updating mario
        self.mario.update(framecount=self.framecount,
                          collisionObjects=self.c_objects,
                          boardWidth=self.width,
                          boardHeight=self.height,
                          time=self.text.time)

        # updating text
        self.text.update(framecount=self.framecount)

        # for restarting the screen when Mario loses a life
        if self.mario.states["hit"] and self.mario.states["size"] == "small":
            self.__init__(self.width, self.height, life=self.mario.life)

    def draw(self):
        pyxel.cls(6)
        # drawing background
        for bg in self.bgObjects:
            bg.draw()
        # drawing powerups
        for powerup in self.pupObjects:
            powerup.draw()
        # drawing blocks)
        for block in self.blockObjects:
            block.draw()
        # drawing enemies
        for enemy in self.enemyObjects:
            enemy.draw()
        # drawing mario
        self.mario.draw()
        # drawing text
        self.text.draw()
