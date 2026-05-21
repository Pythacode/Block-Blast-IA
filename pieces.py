# Dominos
domino_h = [[1, 1]]
domino_v = [[1], [1]]

# Lignes horizontales
line_h3 = [[1, 1, 1]]
line_h4 = [[1, 1, 1, 1]]
line_h5 = [[1, 1, 1, 1, 1]]

# Lignes verticales
line_v3 = [[1], [1], [1]]
line_v4 = [[1], [1], [1], [1]]
line_v5 = [[1], [1], [1], [1], [1]]

# Carrés
square = [[1, 1], [1, 1]]
big_square = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]

# Pièces L (4 rotations)
l0 = [[1, 0], [1, 0], [1, 1]]
l1 = [[0, 0, 1], [1, 1, 1]]
l2 = [[1, 1], [0, 1], [0, 1]]
l3 = [[1, 1, 1], [1, 0, 0]]

# Pièces J (4 rotations)
j0 = [[0, 1], [0, 1], [1, 1]]
j1 = [[1, 0, 0], [1, 1, 1]]
j2 = [[1, 1], [1, 0], [1, 0]]
j3 = [[1, 1, 1], [0, 0, 1]]

# Pièces T (4 rotations)
t0 = [[1, 1, 1], [0, 1, 0]]
t1 = [[1, 0], [1, 1], [1, 0]]
t2 = [[0, 1, 0], [1, 1, 1]]
t3 = [[0, 1], [1, 1], [0, 1]]

# Pièces S (2 rotations)
s0 = [[0, 1, 1], [1, 1, 0]]
s1 = [[1, 0], [1, 1], [0, 1]]

# Pièces Z (2 rotations)
z0 = [[1, 1, 0], [0, 1, 1]]
z1 = [[0, 1], [1, 1], [1, 0]]

# Coins 2×2 (4 variantes)
corner2_a = [[1, 1], [1, 0]]
corner2_b = [[1, 1], [0, 1]]
corner2_c = [[1, 0], [1, 1]]
corner2_d = [[0, 1], [1, 1]]

# Coins 3×3 (4 variantes)
corner3_a = [[1, 1, 1], [1, 0, 0], [1, 0, 0]]
corner3_b = [[1, 1, 1], [0, 0, 1], [0, 0, 1]]
corner3_c = [[1, 0, 0], [1, 0, 0], [1, 1, 1]]
corner3_d = [[0, 0, 1], [0, 0, 1], [1, 1, 1]]

# Diagonales 3 blocs (4 variantes)
diag3_a = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
diag3_b = [[0, 0, 1], [0, 1, 0], [1, 0, 0]]

pieces = [
    domino_h, domino_v,
    line_h3, line_h4, line_h5,
    line_v3, line_v4, line_v5,
    square, big_square,
    l0, l1, l2, l3,
    j0, j1, j2, j3,
    t0, t1, t2, t3,
    s0, s1,
    z0, z1,
    corner2_a, corner2_b, corner2_c, corner2_d,
    corner3_a, corner3_b, corner3_c, corner3_d,
    diag3_a, diag3_b
]
