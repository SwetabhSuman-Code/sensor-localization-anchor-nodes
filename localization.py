import numpy as np

def trilateration(anchors, distances):
    """
    Trilateration using least squares method
    anchors: list of (x, y)
    distances: list of distances to anchors
    """

    A = []
    B = []

    x1, y1 = anchors[0]
    d1 = distances[0]

    for i in range(1, len(anchors)):
        xi, yi = anchors[i]
        di = distances[i]

        A.append([
            2*(xi-x1),
            2*(yi-y1)
        ])

        B.append(
            d1**2 - di**2 - x1**2 + xi**2 - y1**2 + yi**2
        )

    A = np.array(A)
    B = np.array(B)

    position = np.linalg.lstsq(A, B, rcond=None)[0]

    return position[0], position[1]
