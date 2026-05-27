import pyxel
from board import Board

board = Board(250, 200)
pyxel.init(board.width, board.height, fps=60)
pyxel.load("assets/my_resource.pyxres")
pyxel.run(board.update, board.draw)