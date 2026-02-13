# visualisation.py

import matplotlib.pyplot as plt
from typing import Optional
from network import Network


class NetworkVisualizer:

    def __init__(self, network: Network):
        self.network = network

    # ========================================================
    # Raster Visualization
    # ========================================================

    def plot_raster(self, show: bool = True):
        """
        Plot terrain raster.
        """

        x_vals = []
        y_vals = []
        colors = []

        for cell in self.network.raster_cells.values():

            x, y = cell.location
            x_vals.append(x)
            y_vals.append(y)

            if cell.terrain_type == "MOUNTAIN_WATER":
                colors.append("darkblue")
            elif cell.terrain_type == "CITY":
                colors.append("gray")
            else:
                colors.append("lightgreen")

        plt.scatter(x_vals, y_vals, c=colors, s=5)

        if show:
            plt.show()

    # ========================================================
    # Station Visualization
    # ========================================================

    def plot_stations(self, show: bool = True):

        x_vals = []
        y_vals = []

        for node in self.network.nodes.values():
            x, y = node.location
            x_vals.append(x)
            y_vals.append(y)

        plt.scatter(x_vals, y_vals, c="red", s=50, marker="o")

        if show:
            plt.show()

    # ========================================================
    # Built Connections Visualization
    # ========================================================

    def plot_built_connections(self, show: bool = True):

        for segment in self.network.direct_connections.values():
            if not segment.built:
                continue

            path_coords = [
                self.network.raster_cells[cell_id].location
                for cell_id in segment.raster_path
            ]

            xs = [coord[0] for coord in path_coords]
            ys = [coord[1] for coord in path_coords]

            plt.plot(xs, ys)

        if show:
            plt.show()

    # ========================================================
    # Combined View
    # ========================================================

    def plot_network(self):
        """
        Combined view of raster, stations, and built segments.
        """

        plt.figure(figsize=(10, 8))

        self.plot_raster(show=False)
        self.plot_built_connections(show=False)
        self.plot_stations(show=False)

        plt.title("Rail Network Overview")
        plt.xlabel("X")
        plt.ylabel("Y")

        plt.show()

    # ========================================================
    # Relation Visualization (Debug)
    # ========================================================

    def highlight_relation(self, relation_id: str):

        relation = self.network.relations.get(relation_id)
        if not relation:
            print("Relation not found.")
            return

        if relation.best_path_id is None:
            print("No best path assigned.")
            return

        path = self.network.paths[relation.best_path_id]

        plt.figure(figsize=(10, 8))
        self.plot_raster(show=False)
        self.plot_stations(show=False)

        for segment_id in path.segment_ids:
            segment = self.network.direct_connections[segment_id]

            path_coords = [
                self.network.raster_cells[cell_id].location
                for cell_id in segment.raster_path
            ]

            xs = [coord[0] for coord in path_coords]
            ys = [coord[1] for coord in path_coords]

            plt.plot(xs, ys, linewidth=2)

        plt.title(f"Relation {relation_id}")
        plt.show()

    # ========================================================
    # Demand Visualization (Optional)
    # ========================================================

    def plot_segment_demand(self):

        for segment in self.network.direct_connections.values():
            if not segment.built:
                continue

            if hasattr(segment, "demand"):
                thickness = max(1, segment.demand / 1000)
            else:
                thickness = 1

            path_coords = [
                self.network.raster_cells[cell_id].location
                for cell_id in segment.raster_path
            ]

            xs = [coord[0] for coord in path_coords]
            ys = [coord[1] for coord in path_coords]

            plt.plot(xs, ys, linewidth=thickness)

        plt.title("Segment Demand Visualization")
        plt.show()
