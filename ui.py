import pygame
import threading

# def handle_exception(args):
#     print(f"Erreur dans le thread : {args.exc_value}")
#
# threading.excepthook = handle_exception

class ui() :
    def __init__(self, game) :
        self.game = game

        self.x_start = 50
        self.y_start = 50

        # pygame setup

        pygame.init()
        self.screen = pygame.display.set_mode((self.game.GRID_SIZE*100+600, self.game.GRID_SIZE*110))
        self.clock = pygame.time.Clock()
        self.running = True

    def draw_case(self, x:int, y:int, offset_x:int=0, offset_y:int=0, size:int=1) :
        x = x*100+self.x_start + offset_x
        y = y*100+self.y_start + offset_y
        pygame.draw.rect(self.screen, '#ef8dfc', (x, y, 100*size, 100*size))
        pygame.draw.rect(self.screen, '#ff7ae6', (x+10, y+10, (100*size)-20, (100*size)-20))

    def draw_piece(self, piece, x, y, size=1) :
        for i in range(len(piece)) :
            for j in range(len(piece[0])) :
                if piece[i][j] == 1 :
                    offset_x = (-100 * (1 - size)) * j
                    offset_y = (-100 * (1 - size)) * i
                    self.draw_case(x+j, y+i, offset_x=offset_x, offset_y=offset_y, size=size)

    def quit(self) :
        pygame.quit()

    def run(self) :
        #while self.running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

        # fill the self.screen with a color to wipe away anything from last frame
        self.screen.fill("purple")

        self.game.turn()

        if self.game.piece1 :
            self.draw_piece(self.game.piece1, 9, 0, size=0.5)

        if self.game.piece2 :
            self.draw_piece(self.game.piece2, 9, 2.5, size=0.5)

        if self.game.piece3 :
            self.draw_piece(self.game.piece3, 9, 5, size=0.5)

        for y, line in enumerate(self.game.grid) :
            for x, case in enumerate(line) :
                if case :
                    self.draw_case(x, y)

        for i in range(0, self.game.GRID_SIZE*100+1, 100) :
            pygame.draw.line(self.screen, 'black', (i+self.x_start, self.y_start), (i+self.x_start, self.game.GRID_SIZE*100+self.y_start), 5)
            pygame.draw.line(self.screen, 'black', (self.x_start, i+self.y_start), (self.game.GRID_SIZE*100+self.x_start, i+self.y_start), 5)

        # flip() the display to put your work on self.screen
        pygame.display.flip()

        self.clock.tick(60)  # limits FPS to 60
