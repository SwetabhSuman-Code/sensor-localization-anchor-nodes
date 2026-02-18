import numpy as np

def generate_anchors(n=4):
    """Generate anchor nodes"""
    return np.random.uniform(0, 100, (n, 2))


def generate_unknown_nodes(n=5):
    """Generate unknown sensor nodes"""
    return np.random.uniform(0, 100, (n, 2))


def calculate_distances(anchors, unknown):
    """Calculate distances from unknown node"""
    distances = []

    for anchor in anchors:
        d = np.linalg.norm(anchor - unknown)
        distances.append(d)

    return distances


def calculate_error(actual, estimated):
    """Calculate localization error"""
    return np.linalg.norm(np.array(actual) - np.array(estimated))
