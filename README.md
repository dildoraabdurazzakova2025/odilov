# Integrated Efficiency Index (IEI) for truck fleets on mountain corridors
Data and code for: D. Odilov, Sh. Khakimov, N. Arifjanova, Sh. Babakhan, "Integrated Efficiency Index and Robustness Analysis for Digitalised Truck Fleets on Mountain Freight Corridors".

- `inputs.csv` values of source Cases A and B and the anchors of the rules, with sources
- `case_c.csv` Case C values with their table in the source (doi 10.56143/2181-2438-2026-3-132-138); TCO and the terrain ratio are calculated from them
- `iei.py` index with assigned and rule-based scores, robustness analysis (Sects. 2.3, 2.4, 3.2, 3.3); seed 2026
- `results.txt` output of `iei.py`
- `figures.py` Figures 1-3; run after `iei.py`

Run: `pip install -r requirements.txt`, `python3 iei.py`, `python3 figures.py`

Changes in 1.1.0: fuel reference 20 % (was 28.1 %) with range 15-27 %; scores limited to 0-1; uncertainty of the scores transferred from Cases A and C; Case C table with TCO components.

Source studies (earlier work of the authors)
- Case A: Sh. K. Khakimov, D. V. Odilov, "Installation and consumption analysis of fuel level sensors for trucks on the Kokand-Fergana route", Proc. V Int. Sci. Tech. Conf. Actual Issues of Power Supply Systems, 2025, Paper AIPCP25-CF-ICAIPSS2025-00144.
- Case B: Sh. K. Khakimov, D. V. Odilov, U. I. Isokhanov, "The role of digitalization in increasing the efficiency of truck utilization", J. Transp., vol. 3, no. 2, pp. 88-91, 2026, doi: 10.56143/2181-2438-2026-2-88-91 (in Uzbek).
- Case C: Sh. K. Khakimov, D. V. Odilov, U. I. Isokhanov, "Analysis of oil products consumption and exchange processes by trucks moving under the conditions of the Kamchik Pass", J. Transp., vol. 3, no. 3, pp. 132-138, 2026, doi: 10.56143/2181-2438-2026-3-132-138 (in Uzbek).
