from localization import trilateration
from utils import generate_anchor_nodes, generate_unknown_node, calculate_distances


def main():

    print("Sensor Localization using Anchor Nodes\n")

    anchors = generate_anchor_nodes()
    unknown = generate_unknown_node()

    distances = calculate_distances(anchors, unknown)

    estimated = trilateration(anchors, distances)

    print("Anchor Nodes:")
    for i, anchor in enumerate(anchors):
        print(f"Anchor {i+1}: {anchor}")

    print("\nActual Unknown Position:")
    print(unknown)

    print("\nEstimated Position:")
    print(estimated)

    error = ((unknown[0]-estimated[0])**2 + (unknown[1]-estimated[1])**2)**0.5

    print("\nLocalization Error:")
    print(round(error, 4))


if __name__ == "__main__":
    main()
