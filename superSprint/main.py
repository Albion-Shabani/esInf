from game import Game
import lib.g2d as g2d

_game = Game()
g2d.init_canvas((_game.width(),_game.height()), _game.scale())
g2d.main_loop(_game.tick)