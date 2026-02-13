# datacrawling.py

import json
import csv
from typing import Dict, Tuple, List
from dataclasses import dataclass
import math
import os


# ============================================================
# Interne Standard-Datenstrukturen
# (müssen kompatibel mit network.py sein)
# ============================================================

@dataclass
class CensusTractData:
    id: str
    population: int
    centroid: Tuple[float, float]


@dataclass
class RasterCellData:
    id: str
    location: Tuple[int, int]
    terrain_type: str  # "MOUNTAIN_WATER", "CITY", "LAND"
    build_cost: float


# ============================================================
# Hauptklasse DataCrawler
# ============================================================

class DataCrawler:

    def __init__(self,
                 census_file_path: str,
                 terrain_file_path: str,
                 raster_resolution: float):

        self.census_file_path = census_file_path
        self.terrain_file_path = terrain_file_path
        self.raster_resolution = raster_resolution

        self.census_tracts: Dict[str, CensusTractData] = {}
        self.raster_cells: Dict[str, RasterCellData] = {}

    # ========================================================
    # Census Import
    # ========================================================

    def load_census_data(self):
        """
        Import census tract data.
        Expected:
        - id
        - population
        - geometry (or centroid)
        """

        # TODO:
        # - parse GeoJSON or CSV
        # - compute centroid if polygon
        # - create CensusTractData objects
        pass

    # ========================================================
    # Terrain Import
    # ========================================================

    def load_terrain_data(self):
        """
        Import terrain / land classification.
        Must allow classification into:
            - MOUNTAIN_WATER
            - CITY
            - LAND
        """

        # TODO:
        # - read terrain file
        # - convert to grid
        # - classify terrain type
        pass

    # ========================================================
    # Raster Creation
    # ========================================================

    def create_raster(self):
        """
        Convert terrain data into fixed resolution raster grid.
        """

        # TODO:
        # - determine bounding box
        # - create grid with raster_resolution
        # - assign terrain_type per cell
        # - assign build_cost per cell
        pass

    # ========================================================
    # Terrain Classification Logic
    # ========================================================

    def classify_terrain(self, raw_value) -> str:
        """
        Convert raw geographic category
        into one of the 3 terrain classes.
        """

        # Placeholder logic
        if raw_value in ["mountain", "water"]:
            return "MOUNTAIN_WATER"
        elif raw_value in ["urban", "city"]:
            return "CITY"
        else:
            return "LAND"

    def assign_build_cost(self, terrain_type: str) -> float:
        """
        Assign base cost by terrain type.
        """

        if terrain_type == "MOUNTAIN_WATER":
            return 3.0
        elif terrain_type == "CITY":
            return 2.0
        else:
            return 1.0

    # ========================================================
    # Export Standardized Data
    # ========================================================

    def export_processed_data(self, output_folder: str):
        """
        Save standardized census + raster data
        as JSON for network.py consumption.
        """

        os.makedirs(output_folder, exist_ok=True)

        census_path = os.path.join(output_folder, "census_processed.json")
        raster_path = os.path.join(output_folder, "raster_processed.json")

        with open(census_path, "w") as f:
            json.dump(
                {k: vars(v) for k, v in self.census_tracts.items()},
                f,
                indent=2
            )

        with open(raster_path, "w") as f:
            json.dump(
                {k: vars(v) for k, v in self.raster_cells.items()},
                f,
                indent=2
            )

    # ========================================================
    # Master Pipeline
    # ========================================================

    def run(self, output_folder: str):
        """
        Execute full data preparation pipeline.
        """

        print("Loading census data...")
        self.load_census_data()

        print("Loading terrain data...")
        self.load_terrain_data()

        print("Creating raster...")
        self.create_raster()

        print("Exporting processed data...")
        self.export_processed_data(output_folder)

        print("Data preparation complete.")
