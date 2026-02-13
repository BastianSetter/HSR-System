# High-Speed Rail Network Simulation

This project is a modular simulation framework for constructing a high-speed rail (HSR) network based on:

- Population distribution (Census Tracts)
- Terrain-based construction costs
- Time advantage relative to alternatives
- Marginal utility decision rules

The network grows iteratively. A rail segment is built only if its marginal benefit divided by its construction cost exceeds a minimum threshold (`U_MIN`).

The model does not assume fixed demand. Demand emerges from time advantages created by the network.

---

## Structure

- `datacrawling.py`  
  Imports census and geographic data, processes terrain, and exports standardized JSON files.

- `network.py`  
  Core simulation logic:
  - Stations
  - Direct rail segments
  - Paths
  - Origin–destination relations
  - Marginal utility-based build loop

- `visualisation.py`  
  Basic plotting tools for raster, stations, and constructed network.

- `main.ipynb`  
  Jupyter Notebook for interactive testing and experimentation.

---

## Core Logic

For each candidate rail segment:

1. Simulate adding the segment.
2. Recalculate affected paths and relations.
3. Compute marginal benefit.
4. Build the segment only if:

   marginal_utility = marginal_benefit / build_cost >= U_MIN

The process repeats until no segment meets the threshold.

---

## Current Limitations

- No calibrated demand function
- No capacity constraints
- No operating cost model
- No intermodal competition
- No political constraints
- Limited performance optimization

---

## Next Steps

- Improve routing algorithm (real shortest path on raster)
- Refine demand conversion function
- Add operating cost modeling
- Improve caching and performance
- Add validation and logging tools
