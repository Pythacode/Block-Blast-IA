import pieces
import random

class Game() :
    def __init__(self) :

        self.piece1 = None
        self.piece2 = None
        self.piece3 = None
        self.GRID_SIZE = 8

        self.grid = [[1 for _ in range(self.GRID_SIZE)] for _ in range(self.GRID_SIZE)]

    def add_piece(self, piece:int, plateau:list[int], x:int, y:int) :
        if piece == 1 :
            piece = piece1
        elif piece == 2 :
            piece = piece2
        elif piece == 3 :
            piece = piece3
        else :
            raise ValueError
        for i in range(len(piece)) :
            for j in range(len(piece[0])) :
                if y+1 >= len(plateau) or x+1 >= len(plateau[0]) :
                    return False
                if plateau[y+i][x+j] == 0 and piece[i][j] == 1  :
                    # Si la case est vide, que la piece que l'on veut ajouter à un carré à cette emplacement et que la piece doit etre ajouté
                    plateau[y+i][x+j] = 1
                elif plateau[y+i][x+j] == 1 and piece[i][j] == 1 :
                    return False
        return True

    def check(self) :
        rm_line = []
        rm_column = []

        for i, line in enumerate(self.grid) :
            if line == [1 for _ in range(self.GRID_SIZE)] :
                rm_line.append(i)

        for i in range(len(self.grid[0])) :
            column = []
            for line in self.grid :
                column.append(line[i])
            if column == [1 for _ in range(self.GRID_SIZE)] :
                rm_column.append(i)

        for i in rm_line :
            self.grid[i] = [0 for _ in range(self.GRID_SIZE)]
        for i in rm_column :
            for line in self.grid :
                line[i] = 0

    def turn(self) :
        if self.piece1 is None and self.piece2 is None and self.piece3 is None :
            self.piece1 = random.choice(pieces.pieces)
            self.piece2 = random.choice(pieces.pieces)
            self.piece3 = random.choice(pieces.pieces)

        self.check()
