
# 1]
# file = open("data.json", "r")
# json_text = file.read()
# file.close()
# print(json_text)

# 2]

import json
import math

with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


def cal_dist(p1, p2):
    a1 = p2[0] - p1[0]
    a2 = p2[1] - p1[1]

    dist = (a2 * a1 + a2 * a2) ** 0.5
    return dist

package_assign = {}

for package in packages:

    warehouse = package["warehouse"]
    warehouse_pos = warehouses[warehouse]

    nearest = ""
    shortest = 1000

    for agent in agents:

        agent_pos = agents[agent]

        dist = cal_dist(agent_pos, warehouse_pos)
 
        if dist < shortest:
            shortest = dist
            nearest = agent

    package_assign[package["id"]] = nearest


print("Package Assignment")

for pkg in package_assign:
    print(pkg, "assigned to", package_assign[pkg])