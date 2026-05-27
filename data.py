
# Q1]
file = open("data.json", "r")
json_text = file.read()
file.close()
print(json_text)

# Q 2]

import json
with open("data.json", "r") as file:
    data = json.load(file)

warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


def cal_dist(p1, p2):
    x1 = p1[0]
    y1 = p1[1]
    x2 = p2[0]
    y2 = p2[1]
    dist = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return dist


package_assign = {}
for package in packages:
    warehouse = package["warehouse_id"]

    warehouse_pos = []
    for w in warehouses:
        if w["id"] == warehouse:
            warehouse_pos = w["location"]
    nearest = ""
    shortest = 1000

    for agent in agents:
        agent_pos = agent["location"]
        dist = cal_dist(agent_pos,warehouse_pos)

        if dist < shortest:
            shortest = dist
            nearest = agent["id"]
    package_assign[package["id"]] = nearest

for pkg in package_assign:
    print("Assigned to",pkg,package_assign[pkg])

# Q 3]
 
agent_report = {}
for agent in agents:
    agent_report[agent["id"]] = {"distance": 0,"packages": []}

for package in packages:
    warehouse_id = package["warehouse_id"]
    warehouse_pos = []

    for warehouse in warehouses:
        if warehouse["id"] == warehouse_id:
            warehouse_pos = warehouse["location"]
    nearest_agent = ""
    shortest = 1000

    for agent in agents:
        agent_pos = agent["location"]
        distance = cal_dist(agent_pos,warehouse_pos)
        if distance < shortest:
            shortest = distance
            nearest_agent = agent["id"]

    destination = package["destination"]
    delivery_distance = cal_dist(warehouse_pos,destination)
    total = shortest + delivery_distance
    agent_report[nearest_agent]["distance"] += total
    agent_report[nearest_agent]["packages"].append(package["id"])

for agent in agent_report:
    print("\nAgent:", agent)
    print("Packages Delivered:",len(agent_report[agent]["packages"]))
    print("Package List:",agent_report[agent]["packages"])
    print("Total Distance:",round(agent_report[agent]["distance"], 2))

# Q 4]

report = {}
for agent in agents:
    report[agent["id"]] = {"packages_delivered": 0,"total_distance": 0}

for package in packages:
    warehouse_id = package["warehouse_id"]
    warehouse_location = []
    for warehouse in warehouses:
        if warehouse["id"] == warehouse_id:
            warehouse_location = warehouse["location"]

    nearest_agent = ""
    shortest_distance = 1000

    for agent in agents:
        agent_location = agent["location"]
        distance = cal_dist(agent_location,warehouse_location)
        if distance < shortest_distance:
            shortest_distance = distance
            nearest_agent = agent["id"]

    destination = package["destination"]
    delivery_distance = cal_dist(warehouse_location,destination)

    total_distance = shortest_distance + delivery_distance

    report[nearest_agent]["packages_delivered"] += 1
    report[nearest_agent]["total_distance"] += total_distance

for agent in report:
    delivered = report[agent]["packages_delivered"]
    distance = report[agent]["total_distance"]
    if delivered > 0:
        efficiency = distance / delivered
    else:
        efficiency = 0
    report[agent]["total_distance"] = round(distance, 2)
    report[agent]["efficiency"] = round(efficiency, 2)


best_agent = ""
best_efficiency = 1000
for agent in report:
    if report[agent]["efficiency"] < best_efficiency:
        best_efficiency = report[agent]["efficiency"]
        best_agent = agent

report["best_agent"] = best_agent
print("\n REPORT:-\n",report)

# Q 5]
send = {
    "warehouses": warehouses,
    "agents": agents,
    "packages": packages,
    }

with open("report.json", "w") as file:
    json.dump(send, file, indent=4) 