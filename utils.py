import random
import math

def generate_anchor_nodes():
    """Generate 3 anchor nodes"""
    anchors = [
        (0, 0),
        (10, 0),
        (5, 10)
    ]
    return anchors


def generate_unknown_node():
    """Generate random unknown node"""
    return (random.uniform(1, 9), random.uniform(1, 9))


def calculate_distances(anchors, unknown):
    """Calculate distances from unknown to anchors"""
    distances = []

    for anchor in anchors:
        d = math.sqrt(
            (anchor[0] - unknown[0])**2 +
            (anchor[1] - unknown[1])**2
        )
        distances.append(d)

    return distances
