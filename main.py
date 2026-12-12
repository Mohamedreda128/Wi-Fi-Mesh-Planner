class WiFiMeshPlanner:
def init(self, access_points, link_costs):
self.access_points = access_points
self.link_costs = link_costs
self.parent = {ap: ap for ap in access_points}
self.rank = {ap: 0 for ap in access_points}

def find(self, ap):
    if self.parent[ap] != ap:
        self.parent[ap] = self.find(self.parent[ap])
    return self.parent[ap]

def union(self, ap1, ap2):
    root1 = self.find(ap1)
    root2 = self.find(ap2)

    if root1 == root2:
        return False

    if self.rank[root1] < self.rank[root2]:
        self.parent[root1] = root2
    elif self.rank[root1] > self.rank[root2]:
        self.parent[root2] = root1
    else:
        self.parent[root2] = root1
        self.rank[root1] += 1

    return True

def plan_backbone(self):
    edges = sorted(
        self.link_costs,
        key=lambda edge: edge[2]
    )

    backbone = []
    total_cost = 0

    for ap1, ap2, cost in edges:
        if self.union(ap1, ap2):
            backbone.append((ap1, ap2, cost))
            total_cost += cost

            if len(backbone) == len(self.access_points) - 1:
                break

    if len(backbone) != len(self.access_points) - 1:
        raise ValueError(
            "Not all access points can be connected"
        )

    return backbone, total_cost
access_points = ["AP1", "AP2", "AP3", "AP4", "AP5"]

link_costs = [
("AP1", "AP2", 4),
("AP1", "AP3", 2),
("AP1", "AP4", 7),
("AP2", "AP3", 1),
("AP2", "AP4", 5),
("AP2", "AP5", 8),
("AP3", "AP4", 3),
("AP3", "AP5", 6),
("AP4", "AP5", 2)
]

planner = WiFiMeshPlanner(access_points, link_costs)

backbone, total_cost = planner.plan_backbone()

print("Backbone Links:")

for ap1, ap2, cost in backbone:
print(f"{ap1} <-> {ap2}: Cost = {cost}")

print("Total Cost:", total_cost)
