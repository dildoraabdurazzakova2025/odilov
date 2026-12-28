# Integrated Efficiency Index (IEI) for truck fleets on mountain corridors
Data and code for: D. Odilov, Sh. Khakimov, "A Data-Driven Framework for Improving Truck Utilization Efficiency: Integrating Telematics, Digital-Twin Maintenance and Terrain-Adjusted Fuel Modelling on Mountainous Freight Corridors".

- `inputs.csv` values reported for source Cases A, B and C
- `iei.py` index with assigned and rule-based scores, robustness analysis (Sects. 2.3, 2.4, 3.2, 3.3); seed 2026
- `results.txt` output of `iei.py`
- `figures.py` Figures 1-3; run after `iei.py`

Run: `pip install -r requirements.txt`, `python3 iei.py`, `python3 figures.py`
