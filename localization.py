import math

def distance(p1, p2):
    """Calculate Euclidean distance"""
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2)


def trilateration(anchor_positions, distances):
    """
    Estimate unknown sensor position using trilateration
    Requires 3 anchor nodes
    """

    x1, y1 = anchor_positions[0]
    x2, y2 = anchor_positions[1]
    x3, y3 = anchor_positions[2]

    r1, r2, r3 = distances

    A = 2*(x2-x1)
    B = 2*(y2-y1)
    C = r1**2 - r2**2 - x1**2 + x2**2 - y1**2 + y2**2

    D = 2*(x3-x2)
    E = 2*(y3-y2)
    F = r2**2 - r3**2 - x2**2 + x3**2 - y2**2 + y3**2

    x = (C*E - F*B) / (E*A - B*D)
    y = (C*D - A*F) / (B*D - A*E)

    return (x, y)
