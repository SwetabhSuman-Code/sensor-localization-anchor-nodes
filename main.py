from utils import generate_anchors, generate_unknown_nodes, calculate_distances, calculate_error
from localization import trilateration
from visualization import plot_network

def main():

    print("\nSensor Localization System\n")

    anchors = generate_anchors(4)
    unknown_nodes = generate_unknown_nodes(5)

    estimated_nodes = []

    total_error = 0

    for unknown in unknown_nodes:

        distances = calculate_distances(anchors, unknown)

        estimated = trilateration(anchors, distances)

        estimated_nodes.append(estimated)

        error = calculate_error(unknown, estimated)

        total_error += error

        print(f"Actual: {unknown}")
        print(f"Estimated: {estimated}")
        print(f"Error: {error:.4f}\n")

    avg_error = total_error / len(unknown_nodes)

    print(f"Average Error: {avg_error:.4f}")

    plot_network(anchors, unknown_nodes, estimated_nodes)


if __name__ == "__main__":
    main()
