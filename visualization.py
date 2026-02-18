import matplotlib.pyplot as plt

def plot_network(anchors, actual_nodes, estimated_nodes):

    anchors = list(anchors)
    actual_nodes = list(actual_nodes)
    estimated_nodes = list(estimated_nodes)

    ax = [a[0] for a in anchors]
    ay = [a[1] for a in anchors]

    ux = [u[0] for u in actual_nodes]
    uy = [u[1] for u in actual_nodes]

    ex = [e[0] for e in estimated_nodes]
    ey = [e[1] for e in estimated_nodes]

    plt.scatter(ax, ay, c='red', label="Anchors", s=100)
    plt.scatter(ux, uy, c='blue', label="Actual Sensors")
    plt.scatter(ex, ey, c='green', marker='x', label="Estimated Sensors")

    plt.legend()
    plt.title("Sensor Localization using Anchor Nodes")
    plt.xlabel("X")
    plt.ylabel("Y")

    plt.grid()

    plt.show()
