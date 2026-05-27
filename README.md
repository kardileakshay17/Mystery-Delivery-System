# FastBox Mystery Delivery System

## Project Overview
This project simulates a one-day logistics delivery system for FastBox using Python.

The system:
- Reads data from a JSON file
- Assigns packages to nearest agents
- Simulates deliveries
- Calculates total travel distance
- Finds the most efficient agent
- Generates a report.json file

---

## Technologies Used
- Python
- JSON

---

## Approach
1. Parsed the JSON input file.
2. Calculated Euclidean distance between agents and warehouses.
3. Assigned each package to the nearest agent.
4. Simulated delivery routes.
5. Calculated:
   - total packages delivered
   - total distance traveled
   - efficiency
6. Generated final report.json.

---

## Assumptions
1. One package is delivered completely before the next delivery.
2. Nearest agent is selected using Euclidean distance.
3. If two agents are equally near, the first agent found is selected.
4. Efficiency = total_distance / packages_delivered.
5. All coordinates are valid.

---

## How to Run
Run the following command:

```bash
python main.py
