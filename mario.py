import pyxel


class Mario:
    def __init__(self, x:int, y:int, direction:str, life: int, speed: int, board_width, board_height):
        if type(x) != int:
            self.x = 16
        else:
            self.x = x
        if type(y) != int:
            self.y = 250
        else:
            self.y = y
        if type(direction) != str or (direction != "right" and direction != "left"):
            self.direction = "right"
        else:
            self.direction = direction
        self.life = life
        self.sprite = [1, 0, 0, 16, 16]
        self.width = self.sprite[3]
        self.height = self.sprite[4]
        self.xvar = 0
        self.xvar_changing = 0
        self.mh = 0  # the height Mario jumps

        # an attribute for running animation
        self.a = 0

        # collisions
        self.block = {"right": 0, "left": 0, "rest": 0, "over": 0}  # the collision attribute, one for each side

        # for text attributes
        self.score = 0
        self.coins = 0

        # states
        self.states = {"move": False, "jumped": False, "contacted": 0, "hit": False, "size": "small"}

    def moving(self, boardWidth):
        """moves mario left or right with arrow keys.
        If an object is blocking him on one side (ex: self.block[right] > 0) he can't move.
        Also changes xvar when Mario moves on the right side of the screen, this attribute is what all other
        objects in the game depend on to move"""
        self.states["move"] = False
        if pyxel.btn(pyxel.KEY_RIGHT) and self.block["right"] == 0:
            self.states["move"] = True
            self.direction = "right"
        elif pyxel.btn(pyxel.KEY_LEFT) and self.block["left"] == 0:
            self.states["move"] = True
            self.direction = "left"
        if self.states["move"]:
            if self.direction == "right" and self.x < boardWidth//2 - self.width:
                self.x = self.x + 1 # run right
            elif self.direction == "right" and self.x >= boardWidth//2 - self.width:
                self.xvar += 1
            elif self.direction == "left" and self.x > 0:
                self.x = self.x - 1  # run left

    def jump(self, boardHeight, MH=40):
        """applies gravity when mario isn't resting and makes mario jump when UP is pressed.
        MH is the constant for maximum height of a jump"""
        if pyxel.btn(pyxel.KEY_UP) and self.block["rest"] > 0:
            self.states["jumped"] = True
        if self.states["jumped"] and self.mh < MH and self.block["over"] == 0:
            self.mh += 1
            self.y -= 1  # jumping up
        if self.mh == MH or self.block["over"] > 0:
            self.mh = 0
            self.states["jumped"] = False
            if self.block["rest"] > 0:
                self.mh = 0

        if not self.states["jumped"] and self.block["rest"] == 0:
            self.y += 1  # falling down
        if self.y + self.height > boardHeight - 16 * 2:
            self.block["rest"] += 1
            self.y = boardHeight - 16 * 2 - self.height
            self.mh = 0

    def collision(self, objects: list, boardHeight):
        """ When theres an object on the right it's blocked on the right,
        when theres an object under, mario's resting, etc.

        It adds 1 on the side Mario is colliding with for every object in the object list.
        If the side is bigger than zero in the end, Mario can't move on that side.

        There is a condition that takes into account xvar because it doesn't collide if the camera is moving"""
        right, left, rest, over = 0, 0, 0, 0
        for object in objects:
            if self.xvar_changing == self.xvar:
                if object.x - 1 <= self.x + self.width <= object.x + 1 and (
                        object.y < self.y + self.height <= object.y + object.height or
                        object.y < self.y <= object.y + object.height or
                        self.y <= object.y < self.y + self.height or
                        self.y <= object.y + object.height <= self.y + self.height) and\
                        self.x <= object.x + object.width:
                    right += 1
                if object.x + object.width - 1 <= self.x <= object.x + object.width + 1 and \
                        (object.y < self.y + self.height <= object.y + object.height or
                         object.y <= self.y < object.y + object.height or
                         self.y <= object.y < self.y + self.height or
                         self.y <= object.y + object.height <= self.y + self.height
                         ) and self.x >= object.x:
                    left += 1
            else:
                if object.x == self.x + self.width and (
                        object.y < self.y + self.height <= object.y + object.height or
                        object.y < self.y <= object.y + object.height or
                        self.y <= object.y < self.y + self.height or
                        self.y <= object.y + object.height <= self.y + self.height) and\
                        self.x <= object.x + object.width:
                    right += 1
                if object.x + object.width == self.x and \
                        (object.y < self.y + self.height <= object.y + object.height or
                         object.y <= self.y < object.y + object.height or
                         self.y <= object.y < self.y + self.height or
                         self.y <= object.y + object.height <= self.y + self.height
                         ) and self.x >= object.x:
                    left += 1

            if self.y + self.height == boardHeight - 16 * 2:
                rest += 1
            if object.y == self.y + self.height and \
                    (object.x <= self.x <= object.x + object.width or
                     object.x < self.x + self.width < object.x + object.width):
                rest += 1
                self.y = object.y - self.height
            if object.y + object.height == self.y and \
                    (object.x <= self.x <= object.x + object.width or
                     object.x < self.x + self.width < object.x + object.width):
                over += 1
            if self.y == 1:
                over += 1
        self.block["right"], self.block["left"], self.block["rest"], self.block["over"], = right, left, rest, over
        self.xvar_changing = self.xvar + 1

    def contact(self, objects: list):
        """ defines contact from all sides, doesn't matter which, adding 1 for every object contacted.
        Also takes into account all actions when Mario contacts any object."""
        self.states["contacted"] = 0
        self.states["hit"] = False
        for object in objects:
            if (
                    object.x <= self.x + self.width <= object.x + object.width or object.x <= self.x <= object.x + object.width) and (
                    object.y <= self.y <= object.y + object.height or object.y <= self.y + self.height <= object.y + object.height):
                self.states["contacted"] += 1
                object.contacted = True
                if self.block["right"] == 0 and self.block["left"] == 0 and object.type == "enemy":
                    object.life -= 1
                    self.score += 75
                    self.states["jumped"] = True
                    self.mh = 0
                elif object.type == "big_shroom":
                    self.y -= 32
                    self.states["size"] = "big"
                    self.score += 50
                elif object.type == "life_shroom":
                    self.life += 1
                    self.score += 100
                elif object.type == "coin":
                    self.coins += 1
                    self.score += 10
                elif (self.block["right"] > 0 or self.block["left"] > 0) and object.type == "enemy":
                    self.states["hit"] = True
            else:
                object.contacted = False

    def death(self, time):
        """Makes Mario shrink when hit and in big state and lose a life when in small state.
         Also takes time into account and adds the final time to the score"""
        if self.states["hit"]:
            if self.states["size"] == "big":
                self.states["size"] = "small"
            elif self.states["size"] == "small":
                self.life -= 1
        if time == 0:
            self.life = 0

    def animate(self, mario_framecount, smallRunSprites=[[1, 16, 0, 16, 16], [1, 32, 0, 16, 16], [1, 48, 0, 16, 16], [1, 32, 0, 16, 16]],
                bigRunSprites=[[2, 0, 16, 16, 32], [2, 16, 16, 16, 32], [2, 32, 16, 16, 32], [2, 16, 16, 16, 32]]):
        """Changes Marios appearance every 7 frames, taking into account his different states"""
        if self.states["size"] == "small":
            if self.states["jumped"]:
                self.sprite = (1, 0, 16, 16, 16)
            elif self.states["move"] and not self.states["jumped"]:
                if mario_framecount % 7 == 0:  # for animating the sprite every 6 frames
                    self.a += 1
                    if self.a == 4:
                        self.a = 0
                    self.sprite = smallRunSprites[self.a]
            else:
                self.sprite = [1, 0, 0, 16, 16]
        if self.states["size"] == "big":
            if self.states["jumped"]:
                self.sprite = (2, 32, 16, 16, 32)
            elif self.states["move"] and not self.states["jumped"]:
                if mario_framecount % 7 == 0:  # for animating the sprite every 6 frames
                    self.a += 1
                    if self.a == 4:
                        self.a = 0
                    self.sprite = bigRunSprites[self.a]
            else:
                self.sprite = [0, 0, 72, 16, 32]

    def update(self, framecount: int, collisionObjects: list, boardWidth: int, boardHeight: int, time):
        self.height = self.sprite[4]
        self.moving(boardWidth=boardWidth)
        self.jump(boardHeight=boardHeight)
        self.contact(collisionObjects)
        self.collision(collisionObjects, boardHeight=boardHeight)
        self.death(time=time)
        self.animate(mario_framecount=framecount)

    def draw(self):
        if self.direction == "right":
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], self.sprite[3],
                      self.sprite[4], colkey=6)
        elif self.direction == "left":
            pyxel.blt(self.x, self.y, self.sprite[0],
                      self.sprite[1], self.sprite[2], -self.sprite[3],
                      self.sprite[4], colkey=6)
        if self.life < 1:  # GAME OVER screen
            pyxel.cls(0)
            pyxel.blt(85, 85, 2, 0, 0, 80, 16)
        if self.xvar >= 1000:  # WIN screen
            pyxel.cls(0)
            pyxel.blt(85, 85, 0, 32, 32, 16, 16, colkey=6)
            pyxel.blt(85 + 32, 85, 0, 32, 32, 16, 16, colkey=6)
            pyxel.blt(85 + 32*2, 85, 0, 32, 32, 16, 16, colkey=6)
            pyxel.text(85, 85 + 32, "   THANK YOU FOR\n\n  PLAYING OUR GAME\n\n", 7)