import pieces
import game
import ui
import ia

ia = ia.IA()
game = game.Game()
ui = ui.ui(game)

while ui.running:
    ui.run()
ui.quit()
