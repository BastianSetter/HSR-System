# network.py

from dataclasses import dataclass, field
from typing import Dict, List, Set, Tuple, Optional


# ============================================================
# Core Data Classes
# ============================================================

@dataclass
class CensusTract:
    id: str
    population: int
    centroid: Tuple[float, float]
    consumed: bool = False


@dataclass
class RasterCell:
    id: str
    location: Tuple[int, int]
    terrain_type: str  # "MOUNTAIN_WATER", "CITY", "LAND"
    build_cost: float


@dataclass
class StationNode:
    id: str
    location: Tuple[float, float]
    is_existing: bool

    covered_tract_ids: Set[str] = field(default_factory=set)

    customers: float = 0.0
    avg_access_time: float = 0.0
    station_cost: float = 0.0


@dataclass
class DirectConnection:
    """
    Teilstrecke
    """
    id: str
    start_node_id: str
    end_node_id: str

    raster_path: List[str]  # RasterCell IDs

    build_cost: float
    length: float
    built: bool = False

    # Reverse dependency
    used_in_path_ids: Set[str] = field(default_factory=set)


@dataclass
class Path:
    """
    Kombination aus mehreren DirectConnections
    """
    id: str
    segment_ids: List[str]  # DirectConnection IDs

    relation_ids: Set[str] = field(default_factory=set)

    travel_time: float = 0.0
    total_cost: float = 0.0


@dataclass
class Relation:
    """
    OD-Paar
    """
    id: str
    origin_node_id: str
    destination_node_id: str

    path_ids: Set[str] = field(default_factory=set)
    best_path_id: Optional[str] = None

    base_customers: float = 0.0
    current_customers: float = 0.0

class Network:

    def __init__(self,
                 census_tracts: Dict[str, CensusTract],
                 raster_cells: Dict[str, RasterCell],
                 cost_time_tradeoff: float,  # minutes per dollar
                 u_min: float):

        self.census_tracts = census_tracts
        self.raster_cells = raster_cells

        self.cost_time_tradeoff = cost_time_tradeoff
        self.u_min = u_min

        self.nodes: Dict[str, StationNode] = {}
        self.direct_connections: Dict[str, DirectConnection] = {}
        self.paths: Dict[str, Path] = {}
        self.relations: Dict[str, Relation] = {}

    # ========================================================
    # Station Creation
    # ========================================================

    def initialize_existing_stations(self, existing_station_data):
        """
        Create StationNodes from existing rail stations.
        Compute covered census tracts.
        """
        # TODO:
        # - compute isochrone
        # - aggregate population
        # - mark tracts as consumed
        pass

    def create_additional_stations(self):
        """
        Iteratively create new stations based on
        largest uncovered population clusters.
        """
        # TODO:
        # - search best candidate tract
        # - compute isochrone
        # - create node
        pass

    # ========================================================
    # Direct Connections (Teilstrecken)
    # ========================================================

    def generate_candidate_direct_connections(self):
        """
        For each node pair, compute least generalized cost path
        using cost_time_tradeoff.
        """
        # TODO:
        # - raster shortest path
        # - generalized cost =
        #     time + build_cost * cost_time_tradeoff
        pass

    # ========================================================
    # Path Generation
    # ========================================================

    def generate_paths_for_relation(self, relation_id: str):
        """
        Generate all valid segment combinations
        between origin and destination.
        """
        # TODO:
        # - combine DirectConnections
        # - remove dominated paths
        # - update reverse dependencies
        pass

    # ========================================================
    # Relation Initialization
    # ========================================================

    def create_relations(self):
        """
        Create OD-pairs for all node combinations.
        """
        # TODO:
        # - create relation objects
        # - compute base customers
        pass

    # ========================================================
    # Marginal Utility Evaluation
    # ========================================================

    def evaluate_marginal_utility(self, segment_id: str) -> float:
        """
        Compute marginal benefit of building this segment.
        Only count connections that become feasible
        or significantly better.
        """
        # TODO:
        # - simulate building segment
        # - check affected paths
        # - recompute affected relations
        # - compute delta customers
        pass

    # ========================================================
    # Build Loop
    # ========================================================

    def build_next_best_segment(self) -> bool:
        """
        Find segment with highest marginal utility.
        Build it if >= u_min.
        Returns True if built, False if stopping.
        """
        # TODO:
        # - iterate over unbuilt segments
        # - compute marginal utility
        # - build best if above threshold
        pass

    def build_network(self):
        """
        Main build loop.
        """
        while True:
            built = self.build_next_best_segment()
            if not built:
                break

    # ========================================================
    # Update Mechanisms (Dependency Based)
    # ========================================================

    def update_after_segment_built(self, segment_id: str):
        """
        Only update affected paths and relations.
        Uses reverse dependencies.
        """
        # TODO:
        # - get paths via segment.used_in_path_ids
        # - update path travel_time
        # - update affected relations
        pass

    # ========================================================
    # Utility / Helper Placeholders
    # ========================================================

    def compute_travel_time_for_path(self, path_id: str) -> float:
        pass

    def compute_conversion(self, time_advantage: float) -> float:
        pass

    def compute_ticket_prices(self):
        """
        Post-processing step.
        """
        pass
